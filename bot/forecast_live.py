"""Hourly step for the BTC/ETH forecaster (runs in refresh.yml, before the prediction market).

1. Tops up data/extra/{BTC,ETH}_1h.csv with the latest hourly prices (Yahoo; Coinbase fills history via
   fetch_extra.py). The forecaster needs fresh hourly prices.
2. Writes the forecaster's own "ladder" (chance of being above each strike in 1 hour, at the next 00:00 UTC
   close, and in 1 week) to data/forecast/live.json and vault/Predictions/Forecast now.md.
3. Kalshi watch (READ ONLY, no account, no key, never trades): logs Kalshi's public prices for the
   Bitcoin and Ether "above/below" markets next to the forecaster's chance for the same strike and time,
   then, once Kalshi settles them, scores both. This answers the real question, "does the forecaster know
   anything Kalshi's prices don't?", before any money is ever involved. Files: data/kalshi/YYYY-MM.csv and
   data/kalshi/scoreboard.json. If Kalshi can't be reached (the cloud sandbox can't), this part just skips.
"""
from __future__ import annotations

import csv
import json
import math
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

import requests

sys.path.insert(0, str(Path(__file__).resolve().parent))
import forecaster as F  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
EXTRA = ROOT / "data" / "extra"
OUT = ROOT / "data" / "forecast" / "live.json"
NOTE = ROOT / "vault" / "Predictions" / "Forecast now.md"
KDIR = ROOT / "data" / "kalshi"
KALSHI = "https://api.elections.kalshi.com/trade-api/v2"
SERIES = {"BTC": "KXBTCD", "ETH": "KXETHD"}      # hourly "price above $X at <hour>" markets
UA = {"User-Agent": "Mozilla/5.0 (research bot)"}
COLS = ["logged_utc", "coin", "ticker", "close_utc", "strike", "strike_type", "spot", "hours_left",
        "yes_bid", "yes_ask", "last", "forecaster_p", "result"]


# ------------------------------------------------------------------ 1. fresh hourly prices
def top_up_hourly(coin):
    path = EXTRA / f"{coin}_1h.csv"
    r = requests.get(f"https://query1.finance.yahoo.com/v8/finance/chart/{coin}-USD",
                     params={"interval": "1h", "range": "5d"}, headers=UA, timeout=20)
    r.raise_for_status()
    j = r.json()["chart"]["result"][0]
    q = j["indicators"]["quote"][0]
    now = datetime.now(timezone.utc)
    new = {}
    for t, o, h, lo, c, v in zip(j["timestamp"], q["open"], q["high"], q["low"], q["close"], q["volume"]):
        ts = datetime.fromtimestamp(t, timezone.utc)
        if c is None or ts.minute != 0 or ts + timedelta(hours=1) > now:   # only finished hourly bars
            continue
        new[ts.strftime("%Y-%m-%d %H:%M:%S")] = [ts.strftime("%Y-%m-%d %H:%M:%S"), round(o or c, 4), round(h or c, 4),
                                                 round(lo or c, 4), round(c, 4), v or 0]
    rows = {}
    if path.exists():
        with open(path, encoding="utf-8", newline="") as f:
            rd = csv.reader(f)
            next(rd, None)
            for row in rd:
                if row:
                    rows[row[0][:19]] = row
    added = sum(1 for k in new if k not in rows)
    for k, row in new.items():
        if k not in rows:                 # never overwrite history (Coinbase rows stay)
            rows[k] = row
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["time", "open", "high", "low", "close", "volume"])
        for k in sorted(rows):
            w.writerow(rows[k])
    print(f"{coin} hourly: +{added} bars, last {max(rows)}")


# ------------------------------------------------------------------ 2. the forecaster's own ladder
def next_midnight(now):
    return (now + timedelta(days=1)).replace(hour=0, minute=0, second=0, microsecond=0)


def own_ladders(now):
    out = {}
    for coin in ("BTC", "ETH"):
        h = F.load_hourly(coin)
        if not h:
            continue
        t0 = h[-1][0]
        out[coin] = dict(price=h[-1][1], as_of=t0.strftime("%Y-%m-%d %H:%M UTC"),
                         ladders={lab: dict(when=w.strftime("%Y-%m-%d %H:%M UTC"), rows=F.ladder(coin, w, 9, h))
                                  for lab, w in (("next hour", t0 + timedelta(hours=1)),
                                                 ("next 00:00 UTC close", next_midnight(t0)),
                                                 ("one week", t0 + timedelta(days=7)))})
    return out


# ------------------------------------------------------------------ 3. Kalshi watch (read only)
def _num(m, *keys):
    for k in keys:
        v = m.get(k)
        if v not in (None, ""):
            try:
                v = float(v)
            except (TypeError, ValueError):
                continue
            return v if k.endswith("_dollars") else v / 100   # older fields were whole cents
    return None


def kalshi_get(path, **params):
    for i in range(3):
        r = requests.get(f"{KALSHI}{path}", params=params, headers=UA, timeout=20)
        if r.status_code == 429:
            time.sleep(2 * (i + 1))
            continue
        r.raise_for_status()
        return r.json()
    r.raise_for_status()


def kalshi_log(now, hourly):
    KDIR.mkdir(parents=True, exist_ok=True)
    path = KDIR / f"{now:%Y-%m}.csv"
    rows = []
    for coin, series in SERIES.items():
        h = hourly.get(coin)
        if not h:
            continue
        spot = h[-1][1]
        ms, cursor = [], None
        for _ in range(5):                     # page through every open market in the series
            j = kalshi_get("/markets", series_ticker=series, status="open", limit=1000, **({"cursor": cursor} if cursor else {}))
            ms += j.get("markets", [])
            cursor = j.get("cursor")
            if not cursor:
                break
        by_close = {}
        for m in ms:
            if m.get("floor_strike") is None or m.get("strike_type") not in ("greater", "greater_or_equal"):
                continue
            ct = datetime.fromisoformat(m["close_time"].replace("Z", "+00:00"))
            by_close.setdefault(ct, []).append(m)
        # the next event to close, and the first one closing at least 12 hours out (a "daily" one)
        closes = sorted(c for c in by_close if c > now)
        pick = closes[:1] + [c for c in closes if c >= now + timedelta(hours=12)][:1]
        for ct in dict.fromkeys(pick):
            near = sorted(by_close[ct], key=lambda m: abs(float(m["floor_strike"]) - spot))[:7]
            for m in near:
                x = float(m["floor_strike"])
                p = F.prob_above(coin, x, ct, h)
                rows.append([now.strftime("%Y-%m-%d %H:%M"), coin, m["ticker"], ct.strftime("%Y-%m-%d %H:%M"), x,
                             m["strike_type"], round(spot, 2), round((ct - now).total_seconds() / 3600, 2),
                             _num(m, "yes_bid_dollars", "yes_bid"), _num(m, "yes_ask_dollars", "yes_ask"),
                             _num(m, "last_price_dollars", "last_price"), None if p is None else round(p, 4), ""])
    new = not path.exists()
    with open(path, "a", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        if new:
            w.writerow(COLS)
        w.writerows(rows)
    print(f"kalshi: logged {len(rows)} markets")


def kalshi_settle(now):
    """Fill in Kalshi's result for logged markets that have closed, then rebuild the scoreboard."""
    files = sorted(KDIR.glob("*.csv"))[-2:]
    for path in files:
        with open(path, encoding="utf-8", newline="") as f:
            data = list(csv.DictReader(f))
        todo = sorted({r["ticker"] for r in data if not r["result"] and
                       datetime.strptime(r["close_utc"], "%Y-%m-%d %H:%M").replace(tzinfo=timezone.utc) < now - timedelta(minutes=20)})
        got = {}
        for i in range(0, len(todo), 50):
            for m in kalshi_get("/markets", tickers=",".join(todo[i:i + 50]), limit=1000).get("markets", []):
                if m.get("result") in ("yes", "no"):
                    got[m["ticker"]] = m["result"]
        if not got:
            continue
        for r in data:
            if not r["result"] and r["ticker"] in got:
                r["result"] = got[r["ticker"]]
        with open(path, "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=COLS)
            w.writeheader()
            w.writerows(data)
        print(f"kalshi: settled {len(got)} markets in {path.name}")


def scoreboard():
    """Brier score of Kalshi's mid price vs the forecaster on every settled market we logged."""
    rows = []
    for path in sorted(KDIR.glob("*.csv")):
        with open(path, encoding="utf-8", newline="") as f:
            rows += [r for r in csv.DictReader(f) if r["result"] in ("yes", "no") and r["forecaster_p"]
                     and r["yes_bid"] and r["yes_ask"]]
    out = {"n": len(rows)}
    if rows:
        def agg(rs):
            y = [1.0 if r["result"] == "yes" else 0.0 for r in rs]
            k = [(float(r["yes_bid"]) + float(r["yes_ask"])) / 2 for r in rs]
            f = [float(r["forecaster_p"]) for r in rs]
            fee = [0.07 * p * (1 - p) for p in k]
            # paper P&L per contract if we had crossed the spread whenever our chance beat the ask/bid + fee
            pnl, n = 0.0, 0
            for r, yy, ff, fe in zip(rs, y, f, fee):
                ask, bid = float(r["yes_ask"]), float(r["yes_bid"])
                if ff > ask + fe and ask > 0:
                    pnl += yy - ask - fe; n += 1
                elif ff < bid - fe and bid < 1:
                    pnl += (1 - yy) - (1 - bid) - fe; n += 1
            return dict(n=len(rs), kalshi_brier=round(sum((a - b) ** 2 for a, b in zip(k, y)) / len(y), 4),
                        forecaster_brier=round(sum((a - b) ** 2 for a, b in zip(f, y)) / len(y), 4),
                        paper_trades=n, paper_profit_per_trade=round(pnl / n, 4) if n else None)
        out["all"] = agg(rows)
        for coin in ("BTC", "ETH"):
            rs = [r for r in rows if r["coin"] == coin]
            if rs:
                out[coin] = agg(rs)
        out["under_2h"] = agg([r for r in rows if float(r["hours_left"]) <= 2]) if any(float(r["hours_left"]) <= 2 for r in rows) else None
        out["over_12h"] = agg([r for r in rows if float(r["hours_left"]) >= 12]) if any(float(r["hours_left"]) >= 12 for r in rows) else None
    (KDIR / "scoreboard.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    return out


# ------------------------------------------------------------------ vault note
def write_note(state, board, kalshi_error):
    L = ["---", "type: forecast", f"updated: {state['updated_utc']}", "---", "# Forecast now", "",
         "*Rewritten every hour by `bot/forecast_live.py`: hand edits here are lost.*", "",
         "The [[BTC and ETH forecaster]]'s chances that Bitcoin and Ether finish above each price. It forecasts "
         "how far the price can move, not which way (see [[Forecast lab (Dec 2026)]] for why).", ""]
    for coin, d in state.get("ladders", {}).items():
        L.append(f"## {'Bitcoin' if coin == 'BTC' else 'Ether'}: ${d['price']:,.2f} at {d['as_of']}")
        for lab, lad in d["ladders"].items():
            L.append(f"**{lab}** ({lad['when']}): " + " · ".join(f"${r['strike']:,.0f}: {r['p_above'] * 100:.0f}%"
                                                                for r in lad["rows"]))
            L.append("")
    L += ["## Against Kalshi's real prices (read-only watch)"]
    if kalshi_error:
        L.append(f"- Kalshi could not be reached this hour ({kalshi_error[:80]}).")
    if board.get("all"):
        a = board["all"]
        L.append(f"- {a['n']} settled Kalshi markets logged. Brier (lower is better): Kalshi's price {a['kalshi_brier']:.4f}, "
                 f"forecaster {a['forecaster_brier']:.4f}.")
        if a["paper_trades"]:
            L.append(f"- If the forecaster had bought whenever it disagreed by more than the fee: {a['paper_trades']} trades, "
                     f"{a['paper_profit_per_trade'] * 100:+.1f} cents per $1 contract (paper only).")
        L.append("- Hundreds of settled markets are needed before this means anything, and many hourly markets share "
                 "the same price path, so they are not independent.")
    else:
        L.append("- No settled markets logged yet.")
    L += ["", "See also: [[Prediction market]] · [[Forecast lab (Dec 2026)]] · [[Home]]", ""]
    NOTE.parent.mkdir(parents=True, exist_ok=True)
    NOTE.write_text("\n".join(L), encoding="utf-8")


def main():
    now = datetime.now(timezone.utc)
    for coin in ("BTC", "ETH"):
        try:
            top_up_hourly(coin)
        except Exception as e:
            print(f"{coin} hourly top-up failed: {e}")
    hourly = {c: F.load_hourly(c) for c in ("BTC", "ETH")}
    state = dict(updated_utc=now.strftime("%Y-%m-%dT%H:%M:%S+00:00"), ladders=own_ladders(now))
    kerr = None
    try:
        kalshi_log(now, hourly)
        kalshi_settle(now)
    except Exception as e:
        kerr = str(e)
        print("kalshi watch skipped:", kerr[:200])
    board = scoreboard() if KDIR.exists() else {}
    state["kalshi"] = board
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(state, indent=1), encoding="utf-8")
    write_note(state, board, kerr)


if __name__ == "__main__":
    main()
