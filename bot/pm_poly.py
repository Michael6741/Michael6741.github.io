"""Download Polymarket's PAST markets and price history for the prediction-market study (bot/pm_study.py).
Read only, public data, no account, no wallet.

- data/pm/poly/markets3.csv.gz: one row per resolved yes/no market (question, category tags, end time, result)
- data/pm/poly/snaps3.csv.gz: Polymarket's price for YES at fixed hours before the end
  (1, 2, 3, 6, 12, 24, 48, 72, 168), and every hour of the last 72 for sports games (to compare with Kalshi).
  Polymarket's history is the traded/mid price, not the bid and ask, so the study adds a spread cost.

Runs in .github/workflows/pm-data.yml (PC first, GitHub otherwise). Each run carries on where the last stopped.
Usage: python bot/pm_poly.py [minutes=60] [max_events=6000]
"""
from __future__ import annotations

import csv
import gzip
import json
import sys
import time
import zlib
from datetime import datetime, timezone
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parent.parent
D = ROOT / "data" / "pm" / "poly"
GAMMA = "https://gamma-api.polymarket.com"
CLOB = "https://clob.polymarket.com"
UA = {"User-Agent": "Mozilla/5.0 (research bot; read only)"}
HORIZONS = [1, 2, 3, 6, 12, 24, 48, 72, 168]
SINCE = "2024-01-01"
MCOLS = ["event", "slug", "market", "token", "question", "outcomes", "tags", "start_utc", "end_utc", "closed_utc", "volume",
         "result"]
SCOLS = ["market", "h", "ts_utc", "p"]
SPORT_TAGS = {"nba", "nfl", "nhl", "mlb", "ncaab", "cfb", "ncaaf", "epl", "soccer", "college-football",
              "college-basketball"}
_s = requests.Session()
_s.headers.update(UA)


def get(url, **params):
    for i in range(6):
        try:
            r = _s.get(url, params=params, timeout=40)
        except requests.RequestException:
            time.sleep(2 * (i + 1))
            continue
        if r.status_code == 429 or r.status_code >= 500:
            time.sleep(3 * (i + 1))
            continue
        if r.status_code in (400, 404, 422):
            return {}
        r.raise_for_status()
        time.sleep(0.05)
        return r.json()
    raise RuntimeError(f"Polymarket kept failing on {url}")


def probe(name, j):
    p = D / "probe" / f"{name}.json"
    if not p.exists():
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(j, indent=1)[:60000], encoding="utf-8")


def ts(s):
    if not s:
        return None
    try:
        t = datetime.fromisoformat(s.replace("Z", "+00:00"))
        return t if t.tzinfo else t.replace(tzinfo=timezone.utc)
    except ValueError:
        return None


def fmt(t):
    return t.strftime("%Y-%m-%d %H:%M") if t else ""


def jl(x):
    if isinstance(x, list):
        return x
    try:
        return json.loads(x or "[]")
    except (TypeError, ValueError):
        return []


def known():
    p = D / "markets3.csv.gz"
    if not p.exists():
        return set(), set()
    with gzip.open(p, "rt", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    return {r["event"] for r in rows}, {r["market"] for r in rows}


def snaps(mid, hist, end, every_hour, closed=None):
    hist = sorted((int(h["t"]), float(h["p"])) for h in hist if "t" in h and "p" in h)
    if not hist:
        return []
    e = int(end.timestamp()) // 3600 * 3600
    out = []
    for h in (range(1, 73) if every_hour else HORIZONS):
        t = e - h * 3600
        if closed is not None and t > closed.timestamp() - 300:
            continue          # already closed: that price knew the answer
        before = [p for (x, p) in hist if x <= t and x > t - 3 * 3600]   # a price from the last 3 hours
        if before:
            out.append([mid, h, fmt(datetime.fromtimestamp(t, timezone.utc)), round(before[-1], 4)])
    return out


def main(minutes=60.0, max_events=6000):
    t0, budget = time.time(), minutes * 60
    D.mkdir(parents=True, exist_ok=True)
    have_ev, have_m = known()
    pm = D / "markets3.csv.gz"
    ps = D / "snaps3.csv.gz"
    newm, news = not pm.exists(), not ps.exists()
    fm = gzip.open(pm, "at", encoding="utf-8", newline="")
    fs = gzip.open(ps, "at", encoding="utf-8", newline="")
    wm, ws = csv.writer(fm), csv.writer(fs)
    if newm:
        wm.writerow(MCOLS)
    if news:
        ws.writerow(SCOLS)
    n_ev = n_m = n_s = 0
    try:
        for off in range(0, max_events, 100):
            if time.time() - t0 > budget:
                print("time budget used up; the next run carries on")
                break
            try:
                evs = get(f"{GAMMA}/events", closed="true", order="volume", ascending="false", limit=100, offset=off,
                          end_date_min=SINCE)
            except Exception as e:      # noqa: BLE001  (Polymarket refuses offsets past ~2,000)
                print(f"events page at offset {off} failed ({e}); stopping here")
                break
            if isinstance(evs, dict):
                evs = evs.get("data") or evs.get("events") or []
            if not evs:
                break
            probe("events", evs[:2])
            for ev in evs:
                eid = str(ev.get("id"))
                if eid in have_ev:
                    continue
                if time.time() - t0 > budget:
                    break
                tags = [t.get("slug") or t.get("label") or "" for t in ev.get("tags") or [] if isinstance(t, dict)]
                tagset = {t.lower() for t in tags}
                sports_game = bool(tagset & SPORT_TAGS) and " vs" in (ev.get("title") or "").lower()
                # NOT the busiest markets of the event: in a ladder (exact scores, spreads, price ranges) the ones near
                # the final answer get the most trading, so picking by volume peeks at the result and makes long
                # shots look like winners. A fixed pseudo-random 15, chosen by a hash of the market id.
                ms = sorted(ev.get("markets") or [], key=lambda m: zlib.crc32(str(m.get("id")).encode()))[:15]
                for m in ms:
                    mid = str(m.get("id"))
                    if mid in have_m:
                        continue
                    outs, prices, toks = jl(m.get("outcomes")), jl(m.get("outcomePrices")), jl(m.get("clobTokenIds"))
                    if len(outs) != 2 or len(prices) != 2 or len(toks) != 2:
                        continue
                    try:
                        p0 = float(prices[0])
                    except ValueError:
                        continue
                    if p0 > 0.98:
                        res = "yes"
                    elif p0 < 0.02:
                        res = "no"
                    else:
                        continue      # not cleanly resolved
                    # count hours back from the SCHEDULED end (known in advance), never from when it actually
                    # closed, and never use a price from after it closed
                    end, closed = ts(m.get("endDate") or ev.get("endDate")), ts(m.get("closedTime"))
                    if not end:
                        continue
                    try:
                        h = get(f"{CLOB}/prices-history", market=toks[0], startTs=int(end.timestamp()) - 175 * 3600,
                                endTs=int(min(end, closed or end).timestamp()) + 3600, fidelity=60)
                    except Exception as e:      # noqa: BLE001
                        print(f"{mid}: history failed ({e})")
                        continue
                    probe("history", h if isinstance(h, dict) else {"h": h})
                    rows = snaps(mid, (h or {}).get("history") or [], end, sports_game, closed)
                    wm.writerow([eid, ev.get("slug") or "", mid, toks[0], (m.get("question") or "")[:140], "|".join(outs)[:80],
                                 "|".join(tags)[:200], fmt(ts(m.get("startDate"))), fmt(end), fmt(closed),
                                 round(float(m.get("volumeNum") or m.get("volume") or 0)), res])
                    n_m += 1
                    for r in rows:
                        ws.writerow(r)
                        n_s += 1
                have_ev.add(eid)
                n_ev += 1
                if n_ev % 200 == 0:
                    print(f"  {n_ev} events, {n_m} markets, {n_s} prices ({time.time() - t0:.0f}s)")
    finally:
        fm.close()
        fs.close()
        print(f"pm_poly: +{n_ev} events, +{n_m} markets, +{n_s} prices in {time.time() - t0:.0f}s")


if __name__ == "__main__":
    main(float(sys.argv[1]) if len(sys.argv) > 1 else 60, int(sys.argv[2]) if len(sys.argv) > 2 else 6000)
