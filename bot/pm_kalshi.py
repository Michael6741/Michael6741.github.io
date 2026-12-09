"""Download Kalshi's PAST markets in every category (economics, weather, sports, politics, ...) for the
prediction-market study (bot/pm_study.py). Read only, public data, no account, no key.

Kalshi only answers from the home PC (the cloud sandbox is blocked), so this runs in
.github/workflows/pm-data.yml, which picks the PC first.

Steps (each run carries on where the last one stopped, inside a time budget):
1. series.csv: every Kalshi series with its category and fee settings.
2. rank.csv: for each series, how many settled markets and how much volume one page of recent ones has,
   so we study the series people actually trade (top N per category).
3. For the chosen series, settled events from the live API and from Kalshi's archive (/historical/...):
   - markets.csv.gz: one row per market with Kalshi's result (yes/no) and times
   - snaps.csv.gz: Kalshi's best YES bid and ask, last trade and volume at fixed times before the end
     (1, 2, 3, 6, 12, 24, 48, 72, 168 hours), plus the lowest and highest trade in the hour after, which
     tells us whether a resting order at our price would have been filled (for "maker" strategies).
     For sports game series we keep every hour of the last 72, to line up with Polymarket.

Usage: python bot/pm_kalshi.py [minutes=150] [events_per_series=250]
"""
from __future__ import annotations

import csv
import faulthandler
import os
import gzip
import json
import sys
import threading
import time
import zlib
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parent.parent
D = ROOT / "data" / "pm" / "kalshi"
API = "https://api.elections.kalshi.com/trade-api/v2"
UA = {"User-Agent": "Mozilla/5.0 (research bot; read only)"}
HORIZONS = [1, 2, 3, 6, 12, 24, 48, 72, 168]
ARCHIVE_PICK = 6       # markets per archived event (one call each)
TOP_PER_CAT = 8             # series studied per category (by volume, last 45 days)
SKIP_SERIES_PREFIX = ("KXBTC", "KXETH")     # BTC/ETH already studied in bot/kalshi_sim.py
MCOLS = ["series", "category", "event", "ticker", "title", "sub", "result", "open_utc", "close_utc", "exp_utc",
         "volume", "last", "fee_type", "fee_mult", "src", "event_markets"]
SCOLS = ["ticker", "h", "ts_utc", "bid", "ask", "last", "vol", "next_lo", "next_hi"]
_local = threading.local()
STATS = {"calls": 0, "retry": 0}
WORKERS = 4           # parallel requests; more just hits Kalshi's rate limit


def _session():
    if not hasattr(_local, "s"):
        _local.s = requests.Session()
        _local.s.headers.update(UA)
    return _local.s


def get(path, **params):
    for i in range(6):
        try:
            r = _session().get(f"{API}{path}", params=params, timeout=(10, 30))
        except requests.RequestException:
            time.sleep(2 * (i + 1))
            continue
        if r.status_code == 429 or r.status_code >= 500:
            STATS["retry"] += 1
            time.sleep(3 * (i + 1))
            continue
        STATS["calls"] += 1
        if r.status_code == 404:
            return {}
        r.raise_for_status()
        time.sleep(0.07)
        return r.json()
    raise RuntimeError(f"Kalshi kept failing on {path}")


def probe(name, j):
    """Keep one raw sample of each kind of answer, so the code that reads it can be checked."""
    p = D / "probe" / f"{name}.json"
    if not p.exists():
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(j, indent=1)[:60000], encoding="utf-8")


def num(x):
    try:
        return None if x in (None, "") else float(x)
    except (TypeError, ValueError):
        return None


def dollars(d, key):
    """Kalshi gives prices as cents (int) and as *_dollars strings; take dollars."""
    if not isinstance(d, dict):
        return None
    v = num(d.get(f"{key}_dollars"))
    if v is None:
        v = num(d.get(key))
        if v is not None and v > 1.0001:
            v /= 100
    return v


def ts(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00")) if s else None


def fmt(t):
    return t.strftime("%Y-%m-%d %H:%M") if t else ""


# ---------- 1-2: which series ----------
def load_series():
    p = D / "series.csv"
    if p.exists() and time.time() - p.stat().st_mtime < 7 * 86400:
        with open(p, encoding="utf-8", newline="") as f:
            return list(csv.DictReader(f))
    j = get("/series")
    probe("series", {"series": (j.get("series") or [])[:5]})
    rows = []
    for s in j.get("series") or []:
        rows.append(dict(ticker=s.get("ticker", ""), title=(s.get("title") or "")[:120], category=s.get("category") or "",
                         frequency=s.get("frequency") or "", fee_type=s.get("fee_type") or "",
                         fee_mult=s.get("fee_multiplier") if s.get("fee_multiplier") is not None else ""))
    D.mkdir(parents=True, exist_ok=True)
    with open(p, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["ticker", "title", "category", "frequency", "fee_type", "fee_mult"])
        w.writeheader()
        w.writerows(rows)
    print(f"series: {len(rows)}")
    return rows


def rank_series(series, t0, budget):
    """Volume of every series over the last 45 days, from Kalshi's settled events (one pass, ~a few hundred
    calls). Saved to rank.csv; reused for a week."""
    p = D / "rank.csv"
    if p.exists() and time.time() - p.stat().st_mtime < 7 * 86400:
        with open(p, encoding="utf-8", newline="") as f:
            rows = list(csv.DictReader(f))
        if rows and "events" in rows[0]:
            return {r["ticker"]: r for r in rows}, True
    cat = {s["ticker"]: s["category"] for s in series}
    agg, cursor, pages = {}, "", 0
    since = int((datetime.now(timezone.utc) - timedelta(days=45)).timestamp())
    while time.time() - t0 < budget:
        q = dict(status="settled", with_nested_markets="true", limit=200, min_close_ts=since)
        if cursor:
            q["cursor"] = cursor
        j = get("/events", **q)
        evs = j.get("events") or []
        if evs:
            probe("events", {"events": evs[:1]})
        for e in evs:
            st = e.get("series_ticker") or ""
            a = agg.setdefault(st, dict(ticker=st, category=cat.get(st, e.get("category") or ""), events=0, n=0, volume=0.0))
            a["events"] += 1
            for m in e.get("markets") or []:
                a["n"] += 1
                a["volume"] += num(m.get("volume_fp")) or num(m.get("volume")) or 0
        pages += 1
        cursor = j.get("cursor") or ""
        if pages % 50 == 0:
            print(f"  ranking: {pages} pages, {len(agg)} series ({time.time() - t0:.0f}s)")
        if not cursor or not evs:
            break
    complete = not cursor
    with open(p, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["ticker", "category", "events", "n", "volume"])
        w.writeheader()
        for a in sorted(agg.values(), key=lambda a: -a["volume"]):
            a["volume"] = round(a["volume"])
            w.writerow(a)
    if not complete:
        old = time.time() - 8 * 86400      # partial: mark it stale so the next run redoes it
        os.utime(p, (old, old))
    print(f"ranking: {len(agg)} series from {pages} pages ({'complete' if complete else 'partial'})")
    return {a["ticker"]: {k: str(v) for k, v in a.items()} for a in agg.values()}, complete


def choose(series, rank):
    meta = {s["ticker"]: s for s in series}
    by_cat = {}
    for t, r in rank.items():
        m = meta.get(t, {})
        if int(float(r.get("events") or 0)) < 4 or m.get("frequency") in ("fifteen_min", "hourly") \
                or t.startswith(SKIP_SERIES_PREFIX) or t.endswith("15M"):
            continue
        by_cat.setdefault(r["category"] or "Other", []).append((float(r["volume"] or 0), t))
    out = []
    for cat, xs in sorted(by_cat.items()):
        for v, t in sorted(xs, reverse=True)[:TOP_PER_CAT]:
            out.append(meta.get(t, {"ticker": t, "category": cat, "fee_type": "", "fee_mult": ""}))
    return out


# ---------- 3: markets and snapshots ----------
def end_of(m):
    """The moment we count hours back from, known IN ADVANCE. A market that can close early (a game that ends,
    a race that is called) has its close_time rewritten to when that happened, which a bettor couldn't know,
    so for those use the scheduled occurrence (e.g. game start) or expected expiration instead."""
    close = ts(m.get("close_time"))
    sched = [t for t in (ts(m.get("occurrence_datetime")), ts(m.get("expected_expiration_time"))) if t]
    if m.get("can_close_early") and sched:
        return min(sched)
    return min([close] + sched) if close else (min(sched) if sched else None)


def settled_markets(series, hist):
    path = "/historical/markets" if hist else "/markets"
    out, cursor = [], ""
    for _ in range(60):
        p = dict(series_ticker=series, limit=1000)
        if not hist:
            p.update(status="settled", mve_filter="exclude")
        if cursor:
            p["cursor"] = cursor
        j = get(path, **p)
        ms = j.get("markets") or []
        if ms and hist:
            probe("markets_hist", {"markets": ms[:3]})
        out += ms
        cursor = j.get("cursor") or ""
        if not cursor or not ms:
            break
    return [m for m in out if m.get("result") in ("yes", "no")]


def parse_candle(c):
    t = int(c.get("end_period_ts") or 0)
    yb, ya, pr = c.get("yes_bid") or {}, c.get("yes_ask") or {}, c.get("price") or {}
    return t, dollars(yb, "close"), dollars(ya, "close"), dollars(pr, "close"), dollars(pr, "low"), \
        dollars(pr, "high"), num(c.get("volume_fp")) or num(c.get("volume")) or 0.0


def candles_event(series, event, start, end):
    out, s, e = {}, int(start.timestamp()), int(end.timestamp())
    for _ in range(20):
        j = get(f"/series/{series}/events/{event}/candlesticks", start_ts=s, end_ts=e, period_interval=60)
        if j:
            probe("candles_event", {k: (v[:1] if isinstance(v, list) else v) for k, v in j.items()})
        for t, cs in zip(j.get("market_tickers", []) or [], j.get("market_candlesticks", []) or []):
            out.setdefault(t, []).extend(parse_candle(c) for c in cs or [])
        adj = j.get("adjusted_end_ts")
        if not adj or int(adj) >= e or int(adj) <= s:
            break
        s = int(adj)
    return out


def candles_market(series, ticker, start, end, hist):
    path = f"/historical/markets/{ticker}/candlesticks" if hist else f"/series/{series}/markets/{ticker}/candlesticks"
    j = get(path, start_ts=int(start.timestamp()), end_ts=int(end.timestamp()), period_interval=60)
    if j:
        probe("candles_hist" if hist else "candles_market", {k: (v[:2] if isinstance(v, list) else v) for k, v in j.items()})
    return [parse_candle(c) for c in (j.get("candlesticks") or [])]


def pick_markets(ms, hist):
    """Which markets of an event to study. NOT the busiest ones: in a ladder (temperatures, prices, point spreads)
    the strikes near the final answer get the most trading, so picking by volume quietly peeks at the result and
    makes long shots look like winners. Live events: every market (one call fetches them all). Archived events
    cost one call per market, so a fixed pseudo-random 6, chosen by a hash of the ticker (no peeking)."""
    if not hist or len(ms) <= ARCHIVE_PICK:
        return list(ms)
    return sorted(ms, key=lambda m: zlib.crc32(m["ticker"].encode()))[:ARCHIVE_PICK]


def candles_batch(tickers, start, end):
    j = get("/markets/candlesticks", market_tickers=",".join(tickers), start_ts=int(start.timestamp()),
            end_ts=int(end.timestamp()), period_interval=60)
    if j:
        probe("candles_batch", {"markets": [{k: (v[:2] if isinstance(v, list) else v) for k, v in x.items()}
                                            for x in (j.get("markets") or [])[:2]]})
    return {x.get("market_ticker"): [parse_candle(c) for c in x.get("candlesticks") or []]
            for x in j.get("markets") or []}


def snaps_for(ticker, cs, end, every_hour, closed=None):
    """Rows at fixed hours before the end. A candle ending at time T describes the hour before T, so the
    price 'at' T is that candle's close, and the hour after T is the next candle."""
    cs = sorted(x for x in cs if x[0])
    if not cs:
        return []
    by_t = {c[0]: i for i, c in enumerate(cs)}
    e = int(end.timestamp()) // 3600 * 3600
    hs = range(1, 73) if every_hour else HORIZONS
    rows = []
    for h in hs:
        t = e - h * 3600
        if closed is not None and t > closed.timestamp() - 300:
            continue          # the market had already closed: those prices knew the answer
        # latest candle at or before t
        i = None
        if t in by_t:
            i = by_t[t]
        else:
            before = [k for k, c in enumerate(cs) if c[0] <= t]
            i = before[-1] if before else None
        if i is None:
            continue
        _, bid, ask, last, _, _, _ = cs[i]
        if bid is None and ask is None:
            continue
        vol = sum(c[6] for c in cs if t - 86400 < c[0] <= t)
        nxt = [c for c in cs if t < c[0] <= t + 3600]
        lo = min((c[4] for c in nxt if c[4] is not None and c[6] > 0), default=None)
        hi = max((c[5] for c in nxt if c[5] is not None and c[6] > 0), default=None)
        rows.append([ticker, h, fmt(datetime.fromtimestamp(t, timezone.utc)), bid, ask, last, round(vol),
                     "" if lo is None else lo, "" if hi is None else hi])
    return rows


class GzOut:
    """Rows are kept in memory and appended as one gzip block per flush (after every series), so a run that is
    stopped half-way loses at most the series it was on."""
    def __init__(self, name, cols):
        self.p = D / name
        self.cols = cols
        self.rows = []
        self.w = self

    def writerow(self, r):
        self.rows.append(r)

    def flush(self):
        if not self.rows:
            return
        new = not self.p.exists()
        with gzip.open(self.p, "at", encoding="utf-8", newline="") as f:
            w = csv.writer(f)
            if new:
                w.writerow(self.cols)
            w.writerows(self.rows)
        self.rows = []

    def close(self):
        self.flush()


def repair(path):
    """If a run was killed while appending, the file ends in a broken gzip block: keep everything before it."""
    if not path.exists():
        return
    import zlib
    raw = path.read_bytes()
    out, pos = [], 0
    while pos < len(raw):
        d = zlib.decompressobj(zlib.MAX_WBITS | 16)
        try:
            chunk = d.decompress(raw[pos:])
        except zlib.error:
            break
        if not d.eof:
            break
        out.append(chunk)
        pos = len(raw) - len(d.unused_data)
    if pos < len(raw):
        text = b"".join(out)
        text = text[:text.rfind(b"\n") + 1]
        print(f"repaired {path.name}: dropped {len(raw) - pos} broken bytes")
        with gzip.open(path, "wb") as f:
            f.write(text)


def known_events():
    """Events already saved, and how many per (series, live/archive), so each series stops at its quota."""
    p = D / "markets.csv.gz"
    if not p.exists():
        return set(), {}
    seen, count = set(), {}
    with gzip.open(p, "rt", encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            if r["event"] not in seen:
                seen.add(r["event"])
                k = (r["series"], r["src"] == "hist")
                count[k] = count.get(k, 0) + 1
    return seen, count


def collect(chosen, t0, budget, per_series):
    have, count = known_events()
    mo, so = GzOut("markets.csv.gz", MCOLS), GzOut("snaps.csv.gz", SCOLS)
    n_ev = n_m = n_s = 0
    try:
        for s in chosen:
            st = s["ticker"]
            sports_game = s.get("category") == "Sports" and "GAME" in st
            for hist in (False, True):
                if time.time() - t0 > budget:
                    print("time budget used up; the next run carries on")
                    return
                try:
                    ms = settled_markets(st, hist)
                except Exception as e:      # noqa: BLE001
                    print(f"{st} {'hist' if hist else 'live'}: markets failed ({e})")
                    continue
                evs = {}
                for m in ms:
                    evs.setdefault(m.get("event_ticker") or m["ticker"], []).append(m)
                # spread the sample over time (newest first, then every k-th older event), the same pick each run,
                # and stop once this series has its quota
                allev = sorted(evs, key=lambda e: max(m.get("close_time") or "" for m in evs[e]), reverse=True)
                if len(allev) > per_series:
                    step = len(allev) / per_series
                    allev = [allev[int(i * step)] for i in range(per_series)]
                quota = per_series - count.get((st, hist), 0)
                todo = [e for e in allev if e not in have][:max(quota, 0)]
                print(f"{st} [{s.get('category')}] {'archive' if hist else 'live'}: {len(evs)} events, {len(todo)} to fetch")
                def fetch(ev, hist=hist, st=st):
                    if time.time() - t0 > budget:
                        return ev, None, None
                    group = pick_markets(evs[ev], hist)
                    ends = [end_of(m) for m in group]
                    if not all(ends):
                        return ev, group, {}
                    end = max(ends)
                    last_close = max((ts(m.get("close_time")) or end) for m in group)
                    op = min((ts(m.get("open_time")) or end) for m in group)
                    start = max(end - timedelta(hours=170), op)
                    stop = min(end, last_close) + timedelta(hours=1)
                    if stop <= start + timedelta(hours=1):
                        return ev, group, {}      # closed before our window starts: nothing to look at
                    try:
                        if hist:     # archived markets: one call per market (the batch call doesn't serve them)
                            cmap = {m["ticker"]: candles_market(st, m["ticker"], start, stop, True) for m in group}
                        else:
                            cmap = candles_event(st, ev, start, stop)
                    except Exception as e:      # noqa: BLE001
                        print(f"{ev}: candles failed ({e})")
                        return ev, None, None
                    return ev, group, cmap

                with ThreadPoolExecutor(WORKERS) as pool:
                    for ev, group, cmap in pool.map(fetch, todo):
                        if group is None:
                            continue
                        for m in group:
                            me = end_of(m)
                            if not me:
                                continue
                            mo.w.writerow([st, s.get("category", ""), ev, m["ticker"], (m.get("title") or "")[:100],
                                           (m.get("yes_sub_title") or "")[:60], m["result"], fmt(ts(m.get("open_time"))),
                                           fmt(ts(m.get("close_time"))), fmt(me),
                                           round(num(m.get("volume_fp")) or num(m.get("volume")) or 0),
                                           dollars(m, "last_price") or "", s.get("fee_type", ""), s.get("fee_mult", ""),
                                           "hist" if hist else "live", len(evs[ev])])
                            n_m += 1
                            for r in snaps_for(m["ticker"], cmap.get(m["ticker"], []), me, sports_game,
                                               ts(m.get("close_time"))):
                                so.w.writerow(r)
                                n_s += 1
                        have.add(ev)
                        n_ev += 1
                        if n_ev % 200 == 0:
                            print(f"  {n_ev} events, {n_m} markets, {n_s} snapshots ({time.time() - t0:.0f}s)", flush=True)
                mo.flush()
                so.flush()
                if time.time() - t0 > budget:
                    print("time budget used up; the next run carries on")
                    return
    finally:
        mo.close()
        so.close()
        print(f"Kalshi calls: {STATS['calls']}, rate-limit retries: {STATS['retry']}")
        print(f"pm_kalshi: +{n_ev} events, +{n_m} markets, +{n_s} snapshots in {time.time() - t0:.0f}s")


def main(minutes=150.0, per_series=100):
    t0, budget = time.time(), minutes * 60
    D.mkdir(parents=True, exist_ok=True)
    # if anything hangs, print where and stop well before the job's own time limit (the data so far is kept)
    faulthandler.dump_traceback_later(budget + 240, exit=True)
    for name in ("markets.csv.gz", "snaps.csv.gz"):
        repair(D / name)
    try:
        cut = get("/historical/cutoff")
        probe("cutoff", cut)
        print("archive cutoff:", cut)
    except Exception as e:      # noqa: BLE001
        print("cutoff failed:", e)
    series = load_series()
    rank, complete = rank_series(series, t0, budget * 0.5)
    chosen = choose(series, rank)
    with open(D / "chosen.json", "w", encoding="utf-8") as f:
        json.dump([s["ticker"] for s in chosen], f, indent=0)
    print(f"chosen series ({'final' if complete else 'partial ranking'}): {len(chosen)}")
    collect(chosen, t0, budget, per_series)


if __name__ == "__main__":
    main(float(sys.argv[1]) if len(sys.argv) > 1 else 150, int(sys.argv[2]) if len(sys.argv) > 2 else 100)
