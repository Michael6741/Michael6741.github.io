"""Kalshi's 15-minute Bitcoin and Ether up/down markets: a read-only tracker (hourly step in refresh.yml).

READ ONLY: no Kalshi account, no key, no orders, no bets. It reads Kalshi's public market list.

Kalshi runs one market per coin for every 15 minutes (series KXBTC15M and KXETH15M), starting on the
:00, :15, :30 and :45 (Eastern time, the same clock minutes everywhere). Each one asks "will the price be
up in the next 15 minutes?" Kalshi's threshold is the "target price": the average of CF Benchmarks' Real Time
Index (BRTI for Bitcoin, ETHUSD_RTI for Ether) over the 60 seconds before the window opens. YES wins if the
same 60-second average just before the window closes is at least the target, NO wins otherwise.

Each hour this:
1. adds every settled window from the last ~25 hours to data/kalshi/windows15.csv
   (target, Kalshi's final price, result, volume): a growing record of every 15-minute window;
2. writes data/kalshi/live15.json: the window open right now (target, YES/NO prices) plus the last 96
   settled windows per coin, for the site's 15-minute panel when it can't reach Kalshi live;
3. rewrites vault/Predictions/Kalshi 15-minute windows.md.

Browsers can't read Kalshi directly (Kalshi refuses requests that come from another website), so the
site shows Kalshi live only inside the desktop app, which asks Kalshi itself (desktop/app.py, /_app/api/kalshi15).
"""
from __future__ import annotations

import csv
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parent.parent
KDIR = ROOT / "data" / "kalshi"
CSV = KDIR / "windows15.csv"
LIVE = KDIR / "live15.json"
NOTE = ROOT / "vault" / "Predictions" / "Kalshi 15-minute windows.md"
KALSHI = "https://api.elections.kalshi.com/trade-api/v2"
UA = {"User-Agent": "Mozilla/5.0 (research bot; read only)"}
SERIES = {"BTC": "KXBTC15M", "ETH": "KXETH15M"}
COLS = ["coin", "ticker", "open_utc", "close_utc", "target", "final", "move_pct", "result", "volume",
        "open_interest"]


def num(m, *keys):
    for k in keys:
        v = m.get(k)
        try:
            if v not in (None, ""):
                return float(v)
        except (TypeError, ValueError):
            pass
    return None


def markets(series, status, limit):
    r = requests.get(f"{KALSHI}/markets", headers=UA, timeout=20,
                     params={"series_ticker": series, "status": status, "limit": limit})
    r.raise_for_status()
    return r.json().get("markets") or []


def window(coin, m):
    """One market in the shape the web page and the CSV use."""
    target, final = num(m, "floor_strike"), num(m, "expiration_value")
    return {
        "coin": coin, "ticker": m.get("ticker"), "open": m.get("open_time"), "close": m.get("close_time"),
        "target": target, "final": final,
        "move_pct": round((final / target - 1) * 100, 4) if target and final else None,
        "result": m.get("result") or "", "status": m.get("status"),
        "yes_bid": num(m, "yes_bid_dollars"), "yes_ask": num(m, "yes_ask_dollars"),
        "no_bid": num(m, "no_bid_dollars"), "no_ask": num(m, "no_ask_dollars"),
        "last": num(m, "last_price_dollars"),
        "volume": num(m, "volume_fp", "volume"), "open_interest": num(m, "open_interest_fp", "open_interest"),
    }


def main():
    KDIR.mkdir(parents=True, exist_ok=True)
    now = datetime.now(timezone.utc)
    live = {"updated": now.isoformat(timespec="seconds"), "source": "Kalshi public API (hourly snapshot)",
            "coins": {}}
    rows = {}
    if CSV.exists():
        with open(CSV, encoding="utf-8", newline="") as f:
            rows = {r["ticker"]: r for r in csv.DictReader(f)}
    added = 0
    for coin, series in SERIES.items():
        try:
            opened = [window(coin, m) for m in markets(series, "open", 5)]
            settled = [window(coin, m) for m in markets(series, "settled", 100)]
        except requests.RequestException as e:
            print(f"{coin}: Kalshi unreachable ({e})")
            continue
        opened.sort(key=lambda w: w["close"] or "")
        settled = [w for w in settled if w["result"] in ("yes", "no") and w["target"] and w["final"]]
        settled.sort(key=lambda w: w["close"] or "")
        live["coins"][coin] = {"series": series, "open": opened[:1], "settled": settled[-96:]}
        for w in settled:
            if w["ticker"] not in rows:
                added += 1
            rows[w["ticker"]] = {"coin": coin, "ticker": w["ticker"], "open_utc": w["open"], "close_utc": w["close"],
                                 "target": w["target"], "final": w["final"], "move_pct": w["move_pct"],
                                 "result": w["result"], "volume": w["volume"], "open_interest": w["open_interest"]}
    if not live["coins"]:
        print("Kalshi unreachable for both coins; nothing written.")
        return 0
    with open(CSV, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLS)
        w.writeheader()
        for r in sorted(rows.values(), key=lambda r: (r["close_utc"] or "", r["coin"])):
            w.writerow({k: r.get(k, "") for k in COLS})
    LIVE.write_text(json.dumps(live, indent=1), encoding="utf-8")
    write_note(list(rows.values()), now)
    print(f"Kalshi 15-minute windows: {added} new settled, {len(rows)} on record.")
    return 0


def write_note(rows, now):
    lines = ["---", "tags: [kalshi, predictions, generated]", "---",
             "# Kalshi 15-minute windows", "",
             "*Written by `bot/kalshi15.py` every hour; hand edits are lost.* Read only: no account, no bets.", "",
             "Kalshi's 15-minute markets (KXBTC15M, KXETH15M) ask whether [[Bitcoin]] or Ether ends the window at or",
             "above Kalshi's **target price**: the 60-second average of CF Benchmarks' real-time index just before",
             "the window opens. The final price is the same average just before it closes.",
             "Live view: the 15-minute panel on the home page (live Kalshi inside the desktop app).", ""]
    for coin in SERIES:
        r = sorted((x for x in rows if x["coin"] == coin), key=lambda x: x["close_utc"] or "")
        if not r:
            continue
        def ups(xs):
            return sum(1 for x in xs if x["result"] == "yes")
        day, wk = r[-96:], r[-672:]
        moves = [abs(float(x["move_pct"])) for x in day if x.get("move_pct") not in (None, "")]
        lines += [f"## {coin}", "",
                  f"- Windows on record: {len(r)} (since {str(r[0]['open_utc'])[:16].replace('T', ' ')} UTC)",
                  f"- Last 24 hours: {ups(day)} up (YES) / {len(day) - ups(day)} down (NO)",
                  f"- Last 7 days: {ups(wk)} up / {len(wk) - ups(wk)} down ({ups(wk) / len(wk):.0%} up)",
                  f"- Typical move last 24h: ±{sum(moves) / len(moves):.3f}%" if moves else "- Typical move: n/a",
                  "", "| Window (UTC) | Target | Final | Move | Result |", "|---|---|---|---|---|"]
        for x in r[-8:][::-1]:
            lines.append(f"| {str(x['open_utc'])[5:16].replace('T', ' ')}–{str(x['close_utc'])[11:16]} | "
                         f"${float(x['target']):,.2f} | ${float(x['final']):,.2f} | {float(x['move_pct']):+.3f}% | "
                         f"{'UP' if x['result'] == 'yes' else 'DOWN'} |")
        lines.append("")
    lines += [f"Updated {now:%Y-%m-%d %H:%M} UTC. Data: `data/kalshi/windows15.csv`.", ""]
    NOTE.parent.mkdir(parents=True, exist_ok=True)
    NOTE.write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    sys.exit(main())
