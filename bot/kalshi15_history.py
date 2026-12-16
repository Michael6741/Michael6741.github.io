"""Minute-by-minute history of Kalshi's 15-minute Bitcoin and Ether markets (KXBTC15M, KXETH15M). Read only.

For every settled 15-minute window it saves one row per minute: Kalshi's YES bid/ask at the end of that minute,
contracts traded, and Coinbase's price at that moment, next to the window's target, final price and result.
That is what bot/kalshi15_sim.py replays: "what could you have bought, at which price, knowing only what was
visible at that minute".

  python bot/kalshi15_history.py --days 30    # backfill (run on GitHub or the PC; Kalshi blocks the cloud sandbox)
  python bot/kalshi15_history.py              # top-up: only windows not saved yet (hourly, from kalshi15.py)

Output: data/kalshi/history15/<COIN>_<YYYY-MM>.csv.gz (one file per coin per month, by window close).
"""
from __future__ import annotations

import argparse
import csv
import gzip
import io
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parent.parent
HDIR = ROOT / "data" / "kalshi" / "history15"
KALSHI = "https://api.elections.kalshi.com/trade-api/v2"
COINBASE = "https://api.exchange.coinbase.com/products/{}-USD/candles"
UA = {"User-Agent": "Mozilla/5.0 (research bot; read only)"}
SERIES = {"BTC": "KXBTC15M", "ETH": "KXETH15M"}
COLS = ["ticker", "open_utc", "close_utc", "target", "final", "result", "volume_total", "minute",
        "ts", "yes_bid", "yes_ask", "last", "volume", "spot"]
S = requests.Session()
S.headers.update(UA)


def get(url, params=None, tries=5):
    for i in range(tries):
        try:
            r = S.get(url, params=params, timeout=30)
            if r.status_code == 429 or r.status_code >= 500:
                time.sleep(1.5 * (i + 1))
                continue
            if r.status_code >= 400:
                print(f"  {r.status_code} {url} {params} {r.text[:200]}")
                return None
            return r.json()
        except requests.RequestException as e:
            print(f"  retry {url}: {e}")
            time.sleep(1.5 * (i + 1))
    return None


def fnum(v):
    try:
        return None if v in (None, "") else float(v)
    except (TypeError, ValueError):
        return None


def side(c, key, field="close"):
    """Candle sub-object value in dollars, whichever way Kalshi spells it (close_dollars, or close in cents)."""
    o = c.get(key) or {}
    v = fnum(o.get(f"{field}_dollars"))
    if v is None and fnum(o.get(field)) is not None:
        v = fnum(o.get(field)) / 100
    return v


PRICES = ("yes_bid", "yes_ask", "last")


def fix_scale(rows):
    """Kalshi's archive endpoint (windows before mid-Oct 2026) sends `close` already in dollars, so dividing
    by 100 left every price at 0-1c. A real window never sits at 1c or less for all 15 minutes (minute 1 is
    always near 50c), so if a window's prices all look like that, they were dollars: scale them back."""
    vals = [r[k] for r in rows for k in PRICES if r.get(k) is not None]
    if vals and max(vals) <= 0.0101:
        for r in rows:
            for k in PRICES:
                if r.get(k) is not None:
                    r[k] = round(r[k] * 100, 6)
    return rows


def settled_markets(series, since):
    """Every settled market of the series that closed after `since`, from the live and the archive endpoints."""
    out, min_ts = {}, int(since.timestamp())
    for path in ("/markets", "/historical/markets"):
        cursor = ""
        while True:
            p = {"series_ticker": series, "limit": 1000, "cursor": cursor}
            if path == "/markets":
                p.update(status="settled", min_close_ts=min_ts)
            j = get(KALSHI + path, p)
            if not j:
                break
            ms = j.get("markets") or []
            old = False
            for m in ms:
                ct = m.get("close_time") or ""
                if ct and datetime.fromisoformat(ct.replace("Z", "+00:00")) < since:
                    old = True
                    continue
                if m.get("result") in ("yes", "no"):
                    out[m["ticker"]] = (m, path)
            cursor = j.get("cursor") or ""
            if not cursor or not ms or (old and path != "/markets"):
                break
    return out


def coinbase_minutes(coin, start, end):
    """{minute_end_ts: close} from Coinbase 1-minute candles."""
    px, t = {}, start
    while t < end:
        t2 = min(end, t + 300 * 60)
        j = get(COINBASE.format(coin), {"granularity": 60, "start": datetime.fromtimestamp(t, timezone.utc).isoformat(),
                                        "end": datetime.fromtimestamp(t2, timezone.utc).isoformat()})
        for c in j or []:
            px[int(c[0]) + 60] = float(c[4])       # Coinbase stamps a candle by its start; we key by its end
        t = t2
        time.sleep(0.15)
    return px


def candles(series, mk, path):
    o = int(datetime.fromisoformat(mk["open_time"].replace("Z", "+00:00")).timestamp())
    c = int(datetime.fromisoformat(mk["close_time"].replace("Z", "+00:00")).timestamp())
    p = {"start_ts": o, "end_ts": c, "period_interval": 1}
    url = (f"{KALSHI}/historical/markets/{mk['ticker']}/candlesticks" if path.startswith("/historical")
           else f"{KALSHI}/series/{series}/markets/{mk['ticker']}/candlesticks")
    j = get(url, p) or {}
    return o, c, j.get("candlesticks") or []


def load_done():
    done = set()
    for f in HDIR.glob("*.csv.gz"):
        with gzip.open(f, "rt", encoding="utf-8", newline="") as fh:
            done.update(r["ticker"] for r in csv.DictReader(fh))
    return done


def save(coin, rows):
    by_month = {}
    for r in rows:
        by_month.setdefault(r["close_utc"][:7], []).append(r)
    for month, rs in by_month.items():
        f = HDIR / f"{coin}_{month}.csv.gz"
        old = []
        if f.exists():
            with gzip.open(f, "rt", encoding="utf-8", newline="") as fh:
                old = list(csv.DictReader(fh))
        seen = {(r["ticker"], str(r["minute"])) for r in rs}
        allr = [r for r in old if (r["ticker"], r["minute"]) not in seen] + rs
        allr.sort(key=lambda r: (r["close_utc"], int(r["minute"])))
        buf = io.StringIO()
        w = csv.DictWriter(buf, fieldnames=COLS)
        w.writeheader()
        w.writerows(allr)
        with gzip.open(f, "wt", encoding="utf-8", newline="") as fh:
            fh.write(buf.getvalue())


def repair():
    """Re-scale windows saved before fix_scale existed (see its docstring)."""
    fixed = 0
    for f in sorted(HDIR.glob("*.csv.gz")):
        with gzip.open(f, "rt", encoding="utf-8", newline="") as fh:
            rows = list(csv.DictReader(fh))
        by_t = {}
        for r in rows:
            for k in PRICES:
                r[k] = fnum(r.get(k))
            by_t.setdefault(r["ticker"], []).append(r)
        n = 0
        for win in by_t.values():
            before = [r["yes_ask"] for r in win]
            fix_scale(win)
            n += before != [r["yes_ask"] for r in win]
        if n:
            with gzip.open(f, "wt", encoding="utf-8", newline="") as fh:
                w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
                w.writeheader()
                w.writerows({k: ("" if v is None else v) for k, v in r.items()} for r in rows)
            print(f"{f.name}: re-scaled {n} windows")
            fixed += n
    print(f"Re-scaled {fixed} windows.")
    return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--days", type=float, default=1.1, help="how far back to look for windows not saved yet")
    ap.add_argument("--max", type=int, default=0, help="stop after this many windows per coin (0 = all)")
    ap.add_argument("--repair", action="store_true", help="fix the price scale of windows already saved, then stop")
    a = ap.parse_args()
    if a.repair:
        return repair()
    HDIR.mkdir(parents=True, exist_ok=True)
    since = datetime.now(timezone.utc) - timedelta(days=a.days)
    done = load_done()
    total = 0
    for coin, series in SERIES.items():
        mks = settled_markets(series, since)
        todo = sorted((v for k, v in mks.items() if k not in done), key=lambda v: v[0]["close_time"])
        if a.max:
            todo = todo[-a.max:]
        print(f"{coin}: {len(mks)} settled windows since {since:%Y-%m-%d %H:%M}, {len(todo)} to download")
        if not todo:
            continue
        t0 = int(datetime.fromisoformat(todo[0][0]["open_time"].replace("Z", "+00:00")).timestamp())
        t1 = int(datetime.fromisoformat(todo[-1][0]["close_time"].replace("Z", "+00:00")).timestamp())
        spot = coinbase_minutes(coin, t0, t1 + 60)
        rows, first = [], True
        for i, (mk, path) in enumerate(todo):
            o, c, cs = candles(series, mk, path)
            if first and cs:
                print("  sample candle:", cs[0])
                first = False
            by_end = {int(x.get("end_period_ts") or 0): x for x in cs}
            win = []
            for minute in range(15):
                ts = o + 60 * (minute + 1)
                x = by_end.get(ts)
                win.append({"ticker": mk["ticker"], "open_utc": mk["open_time"], "close_utc": mk["close_time"],
                             "target": mk.get("floor_strike"), "final": mk.get("expiration_value"),
                             "result": mk.get("result"), "volume_total": mk.get("volume_fp", mk.get("volume")),
                             "minute": minute + 1, "ts": ts,
                             "yes_bid": side(x, "yes_bid") if x else None, "yes_ask": side(x, "yes_ask") if x else None,
                             "last": side(x, "price") if x else None,
                             "volume": fnum((x or {}).get("volume_fp", (x or {}).get("volume"))),
                             "spot": spot.get(ts)})
            rows += fix_scale(win)
            time.sleep(0.06)
            if (i + 1) % 200 == 0:
                print(f"  {coin}: {i + 1}/{len(todo)}")
                save(coin, rows)
                rows = []
        save(coin, rows)
        total += len(todo)
    print(f"Saved {total} windows.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
