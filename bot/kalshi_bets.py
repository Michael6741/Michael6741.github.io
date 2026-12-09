"""Paper bets against Kalshi's real Bitcoin and Ether prices (hourly step in refresh.yml, after forecast_live.py).

PAPER ONLY: no Kalshi account, no key, no orders. It reads Kalshi's public prices, decides what our
forecasters WOULD buy, writes that down at the real price Kalshi was showing, and settles each bet from
Kalshi's own result. That tells us, with real prices and real fees, whether our forecasts beat Kalshi's.

Each hour:
1. Read Kalshi's open Bitcoin/Ether markets: "above $X" (KXBTCD, KXETHD: hourly, daily 5 PM ET, weekly)
   and price ranges ("between $X and $Y", KXBTC, KXETH). Only the strikes near today's price are looked at.
2. Every bettor in BETTORS gives its chance of YES. If that chance beats Kalshi's ask price plus Kalshi's
   fee plus a safety margin, it "buys" P$10 of YES (or NO, the other way round). One bet per market each.
3. Bets on markets that have closed are settled from Kalshi's result: a winning contract pays $1.
4. data/kalshi/bets.csv (every bet), data/kalshi/bets.json (scores for the web page and the desktop app)
   and vault/Predictions/Kalshi paper bets.md are rewritten.

Bettors are swappable: add a function to BETTORS that returns a chance (0..1) or None to sit out.
"""
from __future__ import annotations

import csv
import json
import math
import os
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

import requests

sys.path.insert(0, str(Path(__file__).resolve().parent))
import forecaster as F  # noqa: E402
import kalshi_rules as KR  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
KDIR = ROOT / "data" / "kalshi"
BETS = KDIR / "bets.csv"
OUT = KDIR / "bets.json"
NOTE = ROOT / "vault" / "Predictions" / "Kalshi paper bets.md"
KALSHI = "https://api.elections.kalshi.com/trade-api/v2"
UA = {"User-Agent": "Mozilla/5.0 (research bot; paper only)"}
SERIES = {"BTC": ("KXBTCD", "KXBTC"), "ETH": ("KXETHD", "KXETH")}   # above/below ladders, then ranges

STAKE = 10.0          # paper dollars per bet
MIN_EDGE = 0.03       # our chance must beat the price + fee by at least 3 cents
MIN_PRICE, MAX_PRICE = 0.05, 0.95   # skip long shots and near-certainties (tiny prices, huge relative errors)
MAX_SPREAD = 0.06     # skip markets where the gap between bid and ask is wide (thin trading)
MIN_HOURS = 0.25      # don't bet in the last 15 minutes
NEAR = 8              # strikes looked at per market time (the ones closest to the price)
TILT = 0.35           # how far the agents' lean moves the forecast (in typical moves), as in predict.py
COLS = ["placed_utc", "bettor", "coin", "series", "ticker", "kind", "floor", "cap", "close_utc", "hours_left",
        "spot", "our_p", "kalshi_mid", "side", "price", "contracts", "fee", "cost", "result", "payout", "profit",
        "settled_utc"]


# ------------------------------------------------------------------ fees and prices
def fee(contracts, price):
    """Kalshi's trading fee: 7% x contracts x price x (1 - price), rounded up to the next cent."""
    return math.ceil(round(0.07 * contracts * price * (1 - price) * 100, 6)) / 100


def _f(m, key):
    v = m.get(key)
    try:
        return None if v in (None, "") else float(v)
    except (TypeError, ValueError):
        return None


def prices(m):
    """(yes_bid, yes_ask, no_ask) in dollars. Kalshi now sends '_dollars' strings; older fields were cents."""
    yb, ya, na = _f(m, "yes_bid_dollars"), _f(m, "yes_ask_dollars"), _f(m, "no_ask_dollars")
    if yb is None and _f(m, "yes_bid") is not None:
        yb = _f(m, "yes_bid") / 100
    if ya is None and _f(m, "yes_ask") is not None:
        ya = _f(m, "yes_ask") / 100
    if na is None and _f(m, "no_ask") is not None:
        na = _f(m, "no_ask") / 100
    if na is None and yb is not None:
        na = round(1 - yb, 4)
    return yb, ya, na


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


# ------------------------------------------------------------------ the bettors
def _prob(coin, m, when, hourly, shift=0.0):
    """Chance this market resolves YES, from the forecaster's chance of being above a price. `shift` moves the
    whole forecast up (+) or down (-) by that fraction of the price."""
    def above(x):
        return F.prob_above(coin, x / math.exp(shift), when, hourly)
    k = kind_of(m)
    if k == "above":
        return above(float(m["floor_strike"]))
    if k == "below":
        p = above(float(m["cap_strike"]))
        return None if p is None else 1 - p
    lo, hi = above(float(m["floor_strike"])), above(float(m["cap_strike"]))
    if lo is None or hi is None:
        return None
    return max(0.0, lo - hi)


def bet_forecaster(coin, m, when, ctx):
    """The BTC/ETH forecaster (bot/forecaster.py): it knows how far prices tend to move, not which way."""
    return _prob(coin, m, when, ctx["hourly"])


def bet_agents_lean(coin, m, when, ctx):
    """The forecaster, nudged up when most crypto agents hold the coin and down when most don't."""
    lean = ctx["lean"].get(coin)
    if lean is None:
        return None
    hours = (when - ctx["hourly"][-1][0]).total_seconds() / 3600
    return _prob(coin, m, when, ctx["hourly"], shift=TILT * lean * ctx["hour_vol"][coin] * math.sqrt(max(hours, 0)))


BETTORS = {
    "Forecaster": bet_forecaster,
    "Forecaster + agents' lean": bet_agents_lean,
}
SIM_RULES = KDIR / "sim_rules.json"


def sim_bettors():
    """Rules picked by the betting simulation (bot/kalshi_sim.py -> data/kalshi/sim_rules.json): {name: rule}."""
    try:
        return {f"{x['name']} ({x['status']})": x["rule"] for x in json.loads(SIM_RULES.read_text(encoding="utf-8"))}
    except (OSError, ValueError, KeyError):
        return {}


def agents_lean():
    """-1..+1 per coin: +1 if every crypto agent holds it, -1 if none do (data/agents.json)."""
    try:
        ag = json.loads((ROOT / "data" / "agents.json").read_text(encoding="utf-8"))["agents"].values()
    except Exception as e:
        print("agents not available:", e)
        return {}
    out = {}
    for coin in ("BTC", "ETH"):
        n = [1 if float((a.get("target") or {}).get(coin) or 0) > 0.001 else 0 for a in ag]
        if n:
            out[coin] = round(2 * sum(n) / len(n) - 1, 3)
    return out


def hour_vol(hourly):
    r = [math.log(b[1] / a[1]) for a, b in zip(hourly[-721:], hourly[-720:]) if a[1] > 0 and b[1] > 0]
    return math.sqrt(sum(x * x for x in r) / len(r)) if r else 0.0


# ------------------------------------------------------------------ live price
def live_spot(coin):
    """The price right now (Coinbase, else Yahoo). The hourly file can be up to an hour old, which would make
    short markets look mispriced when they aren't."""
    try:
        r = requests.get(f"https://api.coinbase.com/v2/prices/{coin}-USD/spot", headers=UA, timeout=10)
        r.raise_for_status()
        return float(r.json()["data"]["amount"])
    except Exception:
        pass
    try:
        r = requests.get(f"https://query1.finance.yahoo.com/v8/finance/chart/{coin}-USD",
                         params={"interval": "1m", "range": "1d"}, headers=UA, timeout=10)
        r.raise_for_status()
        return float(r.json()["chart"]["result"][0]["meta"]["regularMarketPrice"])
    except Exception:
        return None


# ------------------------------------------------------------------ Kalshi
def kalshi_get(path, **params):
    r = requests.get(f"{KALSHI}{path}", params=params, headers=UA, timeout=20)
    r.raise_for_status()
    return r.json()


def open_markets(series):
    out, cursor = [], None
    for _ in range(5):
        j = kalshi_get("/markets", series_ticker=series, status="open", limit=1000, **({"cursor": cursor} if cursor else {}))
        out += j.get("markets", [])
        cursor = j.get("cursor")
        if not cursor:
            break
    return out


def pick_markets(ms, spot, now):
    """Per series: the next market time, the first one 12+ hours away (daily) and the first 3+ days away
    (weekly); in each, the NEAR strikes closest to the price."""
    by = {}
    for m in ms:
        if kind_of(m) is None:
            continue
        ct = datetime.fromisoformat(m["close_time"].replace("Z", "+00:00"))
        if ct > now + timedelta(hours=MIN_HOURS):
            by.setdefault(ct, []).append(m)
    closes = sorted(by)
    pick = closes[:1] + [c for c in closes if c >= now + timedelta(hours=12)][:1] + \
        [c for c in closes if c >= now + timedelta(days=3)][:1]
    out = []
    for ct in dict.fromkeys(pick):
        out += [(ct, m) for m in sorted(by[ct], key=lambda m: abs(centre(m) - spot))[:NEAR]]
    return out


# ------------------------------------------------------------------ ledger
def read_bets():
    if not BETS.exists():
        return []
    with open(BETS, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def write_bets(rows):
    KDIR.mkdir(parents=True, exist_ok=True)
    with open(BETS, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLS)
        w.writeheader()
        w.writerows(rows)


def decide(p, yb, ya, na):
    """('yes'|'no', price) when the chance clears price + fee + margin, else None."""
    if p is None or ya is None or yb is None or na is None:
        return None
    if ya - yb > MAX_SPREAD:
        return None
    if MIN_PRICE <= ya <= MAX_PRICE and p - ya - 0.07 * ya * (1 - ya) >= MIN_EDGE:
        return "yes", ya
    if MIN_PRICE <= na <= MAX_PRICE and (1 - p) - na - 0.07 * na * (1 - na) >= MIN_EDGE:
        return "no", na
    return None


def place_bets(now, bets, ctx, markets):
    """markets: [(coin, series, close_time, market)]. Returns how many bets were added."""
    have = {(b["bettor"], b["ticker"]) for b in bets}
    added = 0
    for coin, series, ct, m in markets:
        yb, ya, na = prices(m)
        if yb is None or ya is None:
            continue
        calls = []
        for name, fn in BETTORS.items():
            if (name, m["ticker"]) in have:
                continue
            try:
                p = fn(coin, m, ct, ctx)
            except Exception as e:
                print(f"{name} failed on {m['ticker']}: {e}")
                p = None
            calls.append((name, p, decide(p, yb, ya, na)))
        sims = {n: r for n, r in ctx.get("sims", {}).items() if (n, m["ticker"]) not in have}
        if sims:
            try:
                pf = bet_forecaster(coin, m, ct, ctx)
            except Exception:
                pf = None
            h = ctx["hourly"]
            r1 = h[-1][1] / h[-2][1] - 1 if len(h) > 2 else 0.0
            r4 = h[-1][1] / h[-5][1] - 1 if len(h) > 5 else 0.0
            hours = (ct - now).total_seconds() / 3600
            for name, rule in sims.items():
                sd = int(KR.decide(rule, math.nan if pf is None else pf, yb, ya, hours, kind_of(m), r1, r4))
                calls.append((name, pf, ("yes", ya) if sd > 0 else ("no", na) if sd < 0 else None))
        for name, p, d in calls:
            if not d:
                continue
            side, px = d
            n = int(STAKE // px)
            if n < 1:
                continue
            fe = fee(n, px)
            k = kind_of(m)
            bets.append(dict(placed_utc=now.strftime("%Y-%m-%d %H:%M"), bettor=name, coin=coin, series=series,
                             ticker=m["ticker"], kind=k, floor=m.get("floor_strike") or "", cap=m.get("cap_strike") or "",
                             close_utc=ct.strftime("%Y-%m-%d %H:%M"), hours_left=round((ct - now).total_seconds() / 3600, 2),
                             spot=round(ctx["spot"][coin], 2), our_p="" if p is None else round(p, 4), kalshi_mid=round((yb + ya) / 2, 4),
                             side=side, price=px, contracts=n, fee=fe, cost=round(n * px + fe, 2),
                             result="", payout="", profit="", settled_utc=""))
            have.add((name, m["ticker"]))
            added += 1
    return added


def settle(now, bets):
    """Fill in Kalshi's result for bets whose market closed at least 10 minutes ago."""
    due = sorted({b["ticker"] for b in bets if not b["result"] and
                  datetime.strptime(b["close_utc"], "%Y-%m-%d %H:%M").replace(tzinfo=timezone.utc) < now - timedelta(minutes=10)})
    got = {}
    for i in range(0, len(due), 50):
        for m in kalshi_get("/markets", tickers=",".join(due[i:i + 50]), limit=1000).get("markets", []):
            got[m["ticker"]] = m
    for t in due:
        if t not in got:          # settled long ago: Kalshi moves old markets to its "historical" endpoint
            try:
                got[t] = kalshi_get(f"/historical/markets/{t}").get("market", {})
            except Exception:
                pass
    n = 0
    for b in bets:
        m = got.get(b["ticker"])
        if b["result"] or not m:
            continue
        res = m.get("result")
        status = m.get("status")
        if res in ("yes", "no"):
            win = res == b["side"]
            payout = float(b["contracts"]) if win else 0.0
        elif status in ("finalized", "settled") and res in ("", None, "void"):
            res, payout = "void", float(b["cost"])     # cancelled market: money back
        else:
            continue
        b.update(result=res, payout=round(payout, 2), profit=round(payout - float(b["cost"]), 2),
                 settled_utc=now.strftime("%Y-%m-%d %H:%M"))
        n += 1
    return n


# ------------------------------------------------------------------ scores
def _yes(b):
    return 1.0 if b["result"] == "yes" else 0.0


def score(bets, now=None):
    now = now or datetime.now(timezone.utc)
    done = [b for b in bets if b["result"] in ("yes", "no")]

    def agg(rs, all_rs):
        st = sum(float(b["cost"]) for b in rs)
        pr = sum(float(b["profit"]) for b in rs)
        wins = sum(1 for b in rs if b["result"] == b["side"])
        o = dict(bets=len(all_rs), settled=len(rs), open=sum(1 for b in all_rs if not b["result"]),
                 wins=wins, hit_rate=round(wins / len(rs), 3) if rs else None,
                 staked=round(st, 2), profit=round(pr, 2), roi=round(pr / st, 4) if st else None,
                 fees=round(sum(float(b["fee"]) for b in rs), 2))
        if rs:
            wp = [b for b in rs if b["our_p"] not in ("", None)]
            if wp:
                o["brier_ours"] = round(sum((float(b["our_p"]) - _yes(b)) ** 2 for b in wp) / len(wp), 4)
            o["brier_kalshi"] = round(sum((float(b["kalshi_mid"]) - _yes(b)) ** 2 for b in rs) / len(rs), 4)
        return o

    out = {"bettors": {}}
    for name in sorted({b["bettor"] for b in bets} | set(BETTORS) | set(sim_bettors())):
        all_rs = [b for b in bets if b["bettor"] == name]
        rs = [b for b in done if b["bettor"] == name]
        o = agg(rs, all_rs)
        o["by_kind"] = {k: agg([b for b in rs if b["kind"] == k], [b for b in all_rs if b["kind"] == k])
                        for k in ("above", "below", "range") if any(b["kind"] == k for b in all_rs)}
        o["by_coin"] = {c: agg([b for b in rs if b["coin"] == c], [b for b in all_rs if b["coin"] == c])
                        for c in ("BTC", "ETH") if any(b["coin"] == c for b in all_rs)}
        o["by_horizon"] = {}
        for lab, lo, hi in (("under 2 hours", 0, 2), ("2 to 30 hours", 2, 30), ("over 30 hours", 30, 1e9)):
            a = [b for b in all_rs if lo <= float(b["hours_left"]) < hi]
            if a:
                o["by_horizon"][lab] = agg([b for b in a if b["result"] in ("yes", "no")], a)
        # calibration: when we said 0-10%, 10-20%... how often did it happen? (vs Kalshi's price for the same bets)
        cal = []
        for i in range(10):
            ours = [b for b in rs if b["our_p"] not in ("", None) and min(int(float(b["our_p"]) * 10), 9) == i]
            ks = [b for b in rs if min(int(float(b["kalshi_mid"]) * 10), 9) == i]
            cal.append(dict(bin=f"{i * 10}-{i * 10 + 10}%",
                            ours_n=len(ours), ours_said=round(sum(float(b["our_p"]) for b in ours) / len(ours), 3) if ours else None,
                            ours_hit=round(sum(_yes(b) for b in ours) / len(ours), 3) if ours else None,
                            kalshi_n=len(ks), kalshi_said=round(sum(float(b["kalshi_mid"]) for b in ks) / len(ks), 3) if ks else None,
                            kalshi_hit=round(sum(_yes(b) for b in ks) / len(ks), 3) if ks else None))
        o["calibration"] = cal
        # running profit by settle day, for the chart
        by_day = {}
        for b in sorted(rs, key=lambda b: b["settled_utc"]):
            d = b["settled_utc"][:10]
            by_day[d] = by_day.get(d, 0.0) + float(b["profit"])
        run, curve = 0.0, []
        for d in sorted(by_day):
            run += by_day[d]
            curve.append([d, round(run, 2)])
        o["curve"] = curve
        out["bettors"][name] = o
    first = min((b["placed_utc"] for b in bets), default=None)
    out["bar"] = dict(settled_markets=len({b["ticker"] for b in done}), need_markets=500,
                      first_bet=first, days=(now - datetime.strptime(first, "%Y-%m-%d %H:%M")
                                             .replace(tzinfo=timezone.utc)).days if first else 0, need_days=30)
    keep = ["placed_utc", "bettor", "coin", "ticker", "kind", "floor", "cap", "close_utc", "hours_left", "spot",
            "our_p", "kalshi_mid", "side", "price", "contracts", "cost", "result", "profit"]
    out["open"] = [{k: b[k] for k in keep} for b in sorted(bets, key=lambda b: b["close_utc"]) if not b["result"]][:60]
    out["recent"] = [{k: b[k] for k in keep} for b in sorted(done, key=lambda b: b["settled_utc"] + b["close_utc"],
                                                              reverse=True)][:60]
    return out


# ------------------------------------------------------------------ vault note
def money(x):
    return f"{'-' if x < 0 else ''}${abs(x):,.2f}"


def write_note(state):
    L = ["---", "type: forecast", f"updated: {state['updated_utc']}", "tags: [kalshi, paper]", "---",
         "# Kalshi paper bets", "",
         "*Rewritten every hour by `bot/kalshi_bets.py`: hand edits here are lost.*", "",
         "Our forecasters' **paper** bets against Kalshi's real prices for Bitcoin and Ether. No account, no money: "
         "each bet is written down at the price Kalshi was really showing (the ask, plus Kalshi's fee) and settled "
         "from Kalshi's own result. A winning contract pays $1. Bets are P$10 each. The forecaster bettors bet only "
         "when their chance beats the price plus the fee by at least 3 cents; the \"Sim\" bettors follow rules picked "
         "by the [[Kalshi betting simulation]] on Kalshi's past markets.", ""]
    s = state.get("status", {})
    if s.get("error"):
        L.append(f"- Kalshi could not be reached on the last run ({s['error'][:90]}).")
    else:
        L.append(f"- Last run {state['updated_utc'][:16]} UTC on {s.get('runner', '?')}: looked at {s.get('markets_seen', 0)} "
                 f"markets, placed {s.get('placed', 0)} bets, settled {s.get('settled', 0)}.")
    L.append("")
    L += ["| Bettor | Bets | Settled | Hit rate | Staked | Profit | Return | Brier ours | Brier Kalshi |",
          "|---|---|---|---|---|---|---|---|---|"]
    for name, o in state["bettors"].items():
        hr = "–" if o["hit_rate"] is None else f"{o['hit_rate'] * 100:.0f}%"
        roi = "–" if o["roi"] is None else f"{o['roi'] * 100:+.1f}%"
        L.append(f"| {name} | {o['bets']} | {o['settled']} | {hr} | {money(o['staked'])} | {money(o['profit'])} | {roi} | "
                 f"{o.get('brier_ours', '–')} | {o.get('brier_kalshi', '–')} |")
    b = state["bar"]
    L += ["", f"**Bar before any Kalshi demo test** (from [[2026-12-08 Forecast lab review]]): {b['settled_markets']} of "
          f"{b['need_markets']} settled markets, {b['days']} of {b['need_days']} days, our Brier below Kalshi's, and a "
          "profit after fees. Even then, a demo test needs Mikey's yes.", "",
          "Reading the numbers: Brier is the average squared gap between a forecast and what happened (lower is "
          "better). \"Brier Kalshi\" scores Kalshi's own mid price on the same bets, so it is the number to beat. "
          "Many markets share the same price move (one day's ladder all moves together), so a few hundred bets are "
          "far fewer independent tests than they look.", "",
          "See also: [[Kalshi betting simulation]] · [[Forecast now]] · [[BTC and ETH forecaster]] · [[Kalshi crypto markets]] · [[Kalshi demo bot]] · "
          "[[Prediction market]] · [[Home]]", ""]
    NOTE.parent.mkdir(parents=True, exist_ok=True)
    NOTE.write_text("\n".join(L), encoding="utf-8")


# ------------------------------------------------------------------ main
def run(now=None, fetch=open_markets, spot_fn=live_spot):
    now = now or datetime.now(timezone.utc)
    bets = read_bets()
    status = dict(runner=os.environ.get("RUNNER_NAME", "local"), markets_seen=0, placed=0, settled=0, error=None)
    try:
        status["settled"] = settle(now, bets)
    except Exception as e:
        status["error"] = f"settle: {e}"
    hourly = {c: F.load_hourly(c) for c in ("BTC", "ETH")}
    ctx = dict(hourly=None, lean=agents_lean(), spot={}, hour_vol={}, sims=sim_bettors())
    markets = []
    for coin, series_list in SERIES.items():
        h = hourly.get(coin)
        if not h:
            continue
        live = spot_fn(coin)
        stale = (now - h[-1][0]).total_seconds() > 1800
        if live:
            h = h + [(now, live)]       # forecast from the price right now, not the last finished hour
        ctx["spot"][coin] = h[-1][1]
        ctx["hour_vol"][coin] = hour_vol(h)
        for s in series_list:
            try:
                picked = pick_markets(fetch(s), h[-1][1], now)
            except Exception as e:
                status["error"] = f"{s}: {e}"
                continue
            if stale and not live:      # old price and no live one: skip markets closing within 3 hours
                picked = [(ct, m) for ct, m in picked if ct > now + timedelta(hours=3)]
            markets += [(coin, s, ct, m) for ct, m in picked]
        hourly[coin] = h
    status["markets_seen"] = len(markets)
    for coin in ("BTC", "ETH"):
        ctx["hourly"] = hourly.get(coin)
        if ctx["hourly"]:
            status["placed"] += place_bets(now, bets, ctx, [x for x in markets if x[0] == coin])
    if bets or BETS.exists():
        write_bets(bets)
    state = dict(updated_utc=now.strftime("%Y-%m-%dT%H:%M:%S+00:00"), status=status, lean=ctx["lean"],
                 rules=dict(stake=STAKE, min_edge=MIN_EDGE, min_price=MIN_PRICE, max_price=MAX_PRICE,
                            max_spread=MAX_SPREAD, fee="0.07 x contracts x price x (1 - price), rounded up to a cent"),
                 **score(bets, now))
    try:
        state["scoreboard"] = json.loads((KDIR / "scoreboard.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        state["scoreboard"] = None
    KDIR.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(state, indent=1), encoding="utf-8")
    write_note(state)
    print(f"kalshi bets: saw {status['markets_seen']} markets, placed {status['placed']}, settled {status['settled']}"
          + (f", error: {status['error']}" if status["error"] else ""))
    return state


if __name__ == "__main__":
    run()
