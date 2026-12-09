"""Download Kalshi's PAST Bitcoin/Ether markets and their prices, for the betting simulation (bot/kalshi_sim.py).

Read only, public data, no account. Kalshi only answers from the home PC (the cloud sandbox is blocked), so
this runs in .github/workflows/kalshi-history.yml, which picks the PC first.

For each settled event (one settle time) of KXBTCD/KXETHD ("above $X") and KXBTC/KXETH (price ranges):
- data/kalshi/history/markets-YYYY-MM.csv.gz: every strike near the settle price, with Kalshi's result (yes/no)
- data/kalshi/history/candles-YYYY-MM.csv.gz: Kalshi's best bid and ask for YES at the end of each hour the market
  was open (for markets open less than 2 hours: the first few minutes, when our bot would bet)

One file per month (by settle date), so only the current month's files change. Runs incrementally: events
already downloaded are skipped. Usage: python bot/kalshi_history.py [days=60] [minutes=25]
"""
from __future__ import annotations

import csv
import gzip
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parent.parent
HDIR = ROOT / "data" / "kalshi" / "history"
API = "https://api.elections.kalshi.com/trade-api/v2"
UA = {"User-Agent": "Mozilla/5.0 (research bot; read only)"}
SERIES = {"KXBTCD": "BTC", "KXETHD": "ETH", "KXBTC": "BTC", "KXETH": "ETH"}
NEAR = 0.05            # keep strikes within 5% of where the price settled (daily/weekly)
NEAR_SHORT = 0.02      # ... and within 2% for hourly markets
BUDGET = 25 * 60       # default: stop after 25 minutes (the next run carries on)
MCOLS = ["ticker", "series", "event", "coin", "kind", "floor", "cap", "open_utc", "close_utc", "result", "settle_value"]
CCOLS = ["ticker", "ts_utc", "bid", "ask", "volume"]
_s = requests.Session()
_s.headers.update(UA)


def get(path, **params):
    for i in range(5):
        try:
            r = _s.get(f"{API}{path}", params=params, timeout=30)
        except requests.RequestException:
            time.sleep(2 * (i + 1))
            continue
        if r.status_code == 429 or r.status_code >= 500:
            time.sleep(2 * (i + 1))
            continue
        r.raise_for_status()
        time.sleep(0.08)          # stay well under Kalshi's public rate limit
        return r.json()
    raise RuntimeError(f"Kalshi kept failing on {path}")


def ts(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00"))


def kind_of(m):
    st = m.get("strike_type")
    if st in ("greater", "greater_or_equal") and m.get("floor_strike") is not None:
        return "above"
    if st in ("less", "less_or_equal") and m.get("cap_strike") is not None:
        return "below"
    if st == "between" and m.get("floor_strike") is not None and m.get("cap_strike") is not None:
        return "range"
    return None


def centre(m):
    k = kind_of(m)
    if k == "range":
        return (float(m["floor_strike"]) + float(m["cap_strike"])) / 2
    return float(m["floor_strike"] if k == "above" else m["cap_strike"])


def settled_events(series, since):
    out, cursor = [], ""
    while True:
        p = dict(series_ticker=series, status="settled", with_nested_markets="true", limit=200,
                 min_close_ts=int(since.timestamp()))
        if cursor:
            p["cursor"] = cursor
        j = get("/events", **p)
        out += j.get("events", [])
        cursor = j.get("cursor") or ""
        if not cursor or not j.get("events"):
            return out


def _d(x):
    try:
        return None if x in (None, "") else float(x)
    except (TypeError, ValueError):
        return None


def event_candles(series, event, start, end, period):
    """{ticker: [(end_ts, bid, ask, volume)]} following Kalshi's adjusted_end_ts when it trims a big request."""
    out, s = {}, int(start.timestamp())
    e = int(end.timestamp())
    for _ in range(20):
        j = get(f"/series/{series}/events/{event}/candlesticks", start_ts=s, end_ts=e, period_interval=period)
        last = s
        for t, cs in zip(j.get("market_tickers", []), j.get("market_candlesticks", []) or []):
            for c in cs or []:
                b, a = _d((c.get("yes_bid") or {}).get("close_dollars")), _d((c.get("yes_ask") or {}).get("close_dollars"))
                out.setdefault(t, []).append((int(c["end_period_ts"]), b, a, c.get("volume_fp") or "0"))
                last = max(last, int(c["end_period_ts"]))
        adj = j.get("adjusted_end_ts")
        if not adj or int(adj) >= e or int(adj) <= s:
            break
        s = int(adj)
    return out


class Shards:
    """Appends rows to markets-YYYY-MM.csv.gz / candles-YYYY-MM.csv.gz, one pair per settle month."""
    def __init__(self):
        self.files = {}

    def writer(self, kind, month):
        key = (kind, month)
        if key not in self.files:
            path = HDIR / f"{kind}-{month}.csv.gz"
            new = not path.exists()
            f = gzip.open(path, "at", encoding="utf-8", newline="")
            w = csv.writer(f)
            if new:
                w.writerow(MCOLS if kind == "markets" else CCOLS)
            self.files[key] = (f, w)
        return self.files[key][1]

    def close(self):
        for f, _ in self.files.values():
            f.close()


def known_events():
    have = set()
    for path in HDIR.glob("markets-*.csv.gz"):
        with gzip.open(path, "rt", encoding="utf-8", newline="") as f:
            have |= {r["event"] for r in csv.DictReader(f)}
    return have


def main(days=60, minutes=25):
    budget = minutes * 60
    t0 = time.time()
    now = datetime.now(timezone.utc)
    HDIR.mkdir(parents=True, exist_ok=True)
    have = known_events()
    out = Shards()
    n_ev = n_m = n_c = 0
    try:
        for series, coin in SERIES.items():
            if time.time() - t0 > budget:
                break
            evs = settled_events(series, now - timedelta(days=days))
            evs = [e for e in evs if e["event_ticker"] not in have and e.get("markets")]
            print(f"{series}: {len(evs)} new settled events")
            for ev in sorted(evs, key=lambda e: e["event_ticker"], reverse=True):     # newest first
                if time.time() - t0 > budget:
                    print("time budget used up; the next run carries on")
                    return
                ms = [m for m in ev["markets"] if kind_of(m) and m.get("result") in ("yes", "no")]
                if not ms:
                    continue
                op = min(ts(m["open_time"]) for m in ms)
                cl = max(ts(m["close_time"]) for m in ms)
                short = (cl - op) <= timedelta(hours=2)
                sv = next((_d(m.get("expiration_value")) for m in ms if _d(m.get("expiration_value"))), None)
                if sv:     # hourly markets rarely move 2%; daily/weekly keep 5% either side
                    ms = [m for m in ms if abs(centre(m) / sv - 1) <= (NEAR_SHORT if short else NEAR)]
                if not ms:
                    continue
                try:
                    if short:   # hourly markets: the first few minutes after they open, 1-minute prices
                        c = event_candles(series, ev["event_ticker"], op, op + timedelta(minutes=4), 1)
                    else:       # daily and weekly: the end of every hour
                        c = event_candles(series, ev["event_ticker"], op, cl, 60)
                except Exception as e:
                    print(f"{ev['event_ticker']}: candles failed ({e})")
                    continue
                month = cl.strftime("%Y-%m")
                wm, wc = out.writer("markets", month), out.writer("candles", month)
                keep = {m["ticker"] for m in ms}
                for m in ms:
                    wm.writerow([m["ticker"], series, ev["event_ticker"], coin, kind_of(m), m.get("floor_strike") or "",
                                 m.get("cap_strike") or "", m["open_time"][:16].replace("T", " "),
                                 m["close_time"][:16].replace("T", " "), m["result"], sv or ""])
                    n_m += 1
                for t, rows in c.items():
                    if t not in keep:
                        continue
                    for e_ts, b, a, v in rows:
                        if b is None or a is None:
                            continue
                        wc.writerow([t, datetime.fromtimestamp(e_ts, timezone.utc).strftime("%Y-%m-%d %H:%M"), b, a, v])
                        n_c += 1
                n_ev += 1
                if n_ev % 100 == 0:
                    print(f"  {n_ev} events, {n_m} markets, {n_c} prices ({time.time() - t0:.0f}s)")
    finally:
        out.close()
        print(f"kalshi history: +{n_ev} events, +{n_m} markets, +{n_c} prices in {time.time() - t0:.0f}s")


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 60, float(sys.argv[2]) if len(sys.argv) > 2 else 25)
