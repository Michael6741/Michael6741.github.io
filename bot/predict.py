"""Play-money prediction market. Runs every hour as a step of the hourly bot (refresh.yml).

What it does, in plain words:
1. Keeps a set of yes/no questions open about things the bot already tracks: "Will Bitcoin close above $X
   on <date>?", "Will SPY close higher...?", "Will the VIX be above X?", "Will unemployment rise?".
   When a question resolves, a fresh one replaces it.
2. Every research agent (31 crypto, 18 stock) turns what it currently holds into a forecast: an agent
   that holds Bitcoin leans "yes, Bitcoin goes up", one that sits in cash leans "no". A neutral
   "Market baseline" trader forecasts from recent volatility alone, with no opinion.
3. Agents spend play money (P$1,000 each, never real money) buying YES or NO shares from an automatic
   market maker (LMSR), which moves the price. The price is the crowd's chance of YES.
4. When the real number comes in (crypto closes, stock closes, FRED economy data), the question resolves:
   each winning share pays P$1. Agents are scored on profit and on the Brier score (how close their
   chances were to what happened; lower is better), and compared with the baseline.
5. Writes data/predict/market.json (the site's Predictions page and the desktop app read it) and
   vault/Predictions/Prediction market.md (rewritten every run, so don't edit it by hand).

No look-ahead: forecasts only use data dated before the question resolves, and a question resolves only
from data on or after its resolve date. Nothing here ever trades real money or touches the real bots.
"""
from __future__ import annotations

import csv
import json
import math
import random
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "predict" / "market.json"
NOTE = ROOT / "vault" / "Predictions" / "Prediction market.md"

B = 120.0             # market maker liquidity: bigger = prices move less per bet
START_CASH = 1000.0   # play money each trader starts with
DAY_STAKE = 40.0      # most a trader spends on one question per new data point
Q_STAKE = 160.0       # most a trader spends on one question in total
EDGE = 0.03           # only bet when your chance differs from the price by at least this
TILT = 0.35           # how strongly an agent's holdings lean its forecast (in standard deviations)
BASE = "Market baseline"
FORECASTER = "BTC/ETH Forecaster"   # bot/forecaster.py: volatility-based chances from the forecast lab
SAFE = {"BIL", "SHY", "IEF", "TLT", "AGG", "GLD", "DBC"}   # not stocks: bonds, T-bills, gold, commodities
JOBS = {"jobs", "jobs2", "brake", "alarms"}               # stock agents that watch unemployment


# ---------------------------------------------------------------- data
def _csv_series(path, date_col="date", val_col="close"):
    out = []
    try:
        with open(path, encoding="utf-8", newline="") as f:
            for r in csv.DictReader(f):
                try:
                    out.append((r[date_col][:10], float(r[val_col])))
                except (KeyError, ValueError, TypeError):
                    pass
    except OSError:
        pass
    return sorted(out)


def load_series():
    s = {"BTC": _csv_series(ROOT / "data/history/BTC.csv"), "ETH": _csv_series(ROOT / "data/history/ETH.csv")}
    fred = {}
    try:
        with open(ROOT / "data/feed/economy.csv", encoding="utf-8", newline="") as f:
            for r in csv.DictReader(f):
                try:
                    fred.setdefault(r["series"], []).append((r["date"][:10], float(r["value"])))
                except (KeyError, ValueError):
                    pass
    except OSError:
        pass
    for k in ("VIXCLS", "DGS10", "UNRATE"):
        s[k] = sorted(fred.get(k, []))
    cpi = sorted(fred.get("CPIAUCSL", []))
    by = dict(cpi)
    yoy = []
    for d, v in cpi:
        y, m = int(d[:4]), int(d[5:7])
        prev = by.get(f"{y - 1:04d}-{m:02d}-01")
        if prev:
            yoy.append((d, round((v / prev - 1) * 100, 2)))
    s["CPI_YOY"] = yoy
    try:
        sys.path.insert(0, str(ROOT / "bot"))
        from stocks_engine import load_prices
        px = load_prices()
        for t in ("SPY", "QQQ"):
            col = px[t].dropna().iloc[-400:]
            s[t] = [(d.strftime("%Y-%m-%d"), float(v)) for d, v in col.items()]
    except Exception as e:  # stock data missing: stock questions just wait
        print("stock prices not available:", e)
        s["SPY"] = s["QQQ"] = []
    return s


# What each question type is about. kind "date": resolves on the first value on/after a date.
# kind "next": resolves on the next new value of a monthly series. "log": prices (moves are in percent).
TEMPLATES = {
    "btc_up":   dict(series="BTC", kind="date", days=7, scale="log", dir="above", who="crypto", round=500,
                     text="Will Bitcoin close above ${x:,.0f} on {d}?", topic="Bitcoin"),
    "btc_day":  dict(series="BTC", kind="date", days=1, scale="log", dir="above", who="crypto", round=250,
                     text="Will Bitcoin close above ${x:,.0f} on {d}? (1-day, Kalshi-style)", topic="Bitcoin"),
    "eth_day":  dict(series="ETH", kind="date", days=1, scale="log", dir="above", who="crypto", round=10,
                     text="Will Ether close above ${x:,.0f} on {d}? (1-day, Kalshi-style)", topic="Ether"),
    "btc_drop": dict(series="BTC", kind="date", days=14, scale="log", dir="below", who="crypto", round=500, move=-0.08,
                     text="Will Bitcoin close below ${x:,.0f} (about 8% down) on {d}?", topic="Bitcoin"),
    "eth_up":   dict(series="ETH", kind="date", days=7, scale="log", dir="above", who="crypto", round=25,
                     text="Will Ether close above ${x:,.0f} on {d}?", topic="Ether"),
    "spy_up":   dict(series="SPY", kind="date", days=7, scale="log", dir="above", who="stock", round=0.01,
                     text="Will SPY (the S&P 500) close above ${x:,.2f} on {d}?", topic="S&P 500"),
    "qqq_up":   dict(series="QQQ", kind="date", days=7, scale="log", dir="above", who="stock", round=0.01,
                     text="Will QQQ (the Nasdaq 100) close above ${x:,.2f} on {d}?", topic="Nasdaq"),
    "vix_up":   dict(series="VIXCLS", kind="date", days=7, scale="log", dir="above", who="stock_inv", round=0.5,
                     text="Will the VIX fear gauge be above {x:.1f} on {d}?", topic="VIX"),
    "t10_up":   dict(series="DGS10", kind="date", days=14, scale="lin", dir="above", who="none", round=0.01,
                     text="Will the 10-year Treasury yield be above {x:.2f}% on {d}?", topic="Rates"),
    "unrate":   dict(series="UNRATE", kind="next", scale="lin", dir="above", who="jobs", round=0.1,
                     text="Will the next unemployment rate be above {x:.1f}%?", topic="Jobs"),
    "cpi":      dict(series="CPI_YOY", kind="next", scale="lin", dir="above", who="none", round=0.01,
                     text="Will yearly inflation (CPI) in the next report be above {x:.2f}%?", topic="Inflation"),
}
FRESH = {"date": 6, "next": 75}   # don't open a question on data older than this many days


def _bdays(a: str, b: str, crypto: bool) -> int:
    """Price steps between two dates: calendar days for crypto, weekdays for stocks and FRED."""
    d0, d1 = date.fromisoformat(a), date.fromisoformat(b)
    if d1 <= d0:
        return 0
    if crypto:
        return (d1 - d0).days
    return sum(1 for i in range(1, (d1 - d0).days + 1) if (d0 + timedelta(i)).weekday() < 5)


def _phi(z):
    return 0.5 * (1 + math.erf(z / math.sqrt(2)))


def _vol(series, scale, n=60):
    v = [x for _, x in series[-(n + 1):]]
    ch = [(math.log(b / a) if scale == "log" else b - a) for a, b in zip(v, v[1:]) if a > 0 and b > 0]
    if len(ch) < 10:
        return None
    m = sum(ch) / len(ch)
    return max(math.sqrt(sum((c - m) ** 2 for c in ch) / (len(ch) - 1)), 1e-6)


def forecast(q, series, tilt, today):
    """Chance of YES for one trader. tilt -1..+1 leans the expected move down/up by TILT standard deviations."""
    t = TEMPLATES[q["template"]]
    s = [r for r in series if r[0] < q["resolve_date"]] if t["kind"] == "date" else series
    if not s:
        return None
    last_d, last = s[-1]
    x = q["threshold"]
    if t["kind"] == "next":
        # monthly number: how often has it moved by more than this, month to month? (with a small prior)
        v = [b for _, b in series]
        ch = [b - a for a, b in zip(v, v[1:])]
        if len(ch) < 6:
            return None
        need = x - last
        up = (sum(1 for c in ch if c > need + 1e-9) + 1) / (len(ch) + 2)
        p = up if t["dir"] == "above" else 1 - up
        return min(0.97, max(0.03, p + 0.08 * tilt))
    steps = max(_bdays(last_d, q["resolve_date"], t["who"] == "crypto"), 1)
    sig = _vol(s, t["scale"])
    if sig is None:
        return None
    sd = sig * math.sqrt(steps)
    gap = math.log(x / last) if t["scale"] == "log" else x - last
    p_above = _phi((TILT * tilt * sd - gap) / sd)
    p = p_above if t["dir"] == "above" else 1 - p_above
    return min(0.99, max(0.01, p))


# ---------------------------------------------------------------- traders
def load_traders():
    """Every trader and how it leans on each kind of question (tilt -1..+1, or None = no opinion, sits out)."""
    tr = {BASE: dict(name=BASE, family="Baseline", side="both", note="", lean={}),
          FORECASTER: dict(name=FORECASTER, family="Forecaster", side="crypto", note="BTC and ETH forecaster", lean={})}
    try:
        ag = json.loads((ROOT / "data/agents.json").read_text(encoding="utf-8"))["agents"]
        for name, a in ag.items():
            tgt = a.get("target") or {}
            lean = {c: (1.0 if float(tgt.get(c) or 0) > 0.001 else -1.0) for c in ("BTC", "ETH")}
            tr[name] = dict(name=name, family=a.get("family", ""), side="crypto", note=f"{name} agent", lean=lean)
    except Exception as e:
        print("crypto agents not available:", e)
    try:
        team = json.loads((ROOT / "data/stocks/team_target.json").read_text(encoding="utf-8"))["agents"]
        fam = {}
        try:
            fam = {a["key"]: a.get("family", "") for a in
                   json.loads((ROOT / "data/stocks/site.json").read_text(encoding="utf-8"))["agents"]}
        except Exception:
            pass
        for key, a in team.items():
            w = a.get("weights") or {}
            eq = min(1.0, sum(float(v) for k, v in w.items() if k not in SAFE))
            bull = 2 * eq - 1
            lean = {"SPY": bull, "QQQ": bull, "VIXCLS": -bull}
            if key in JOBS:
                lean["UNRATE"] = -bull
            name = a.get("name", key)
            tr[f"stock:{key}"] = dict(name=name, family=fam.get(key, "Stock"), side="stock",
                                      note=f"{name} (stock agent)", lean=lean)
    except Exception as e:
        print("stock agents not available:", e)
    return tr


def forecaster_p(q, hourly):
    """The forecaster's chance of YES on a BTC/ETH question (None = sits out). A close dated D is the price at
    the end of day D (00:00 UTC the next morning)."""
    if q["series"] not in ("BTC", "ETH") or q["kind"] != "date" or not hourly.get(q["series"]):
        return None
    try:
        import forecaster
        when = datetime.fromisoformat(q["resolve_date"]).replace(tzinfo=timezone.utc) + timedelta(days=1)
        p = forecaster.prob_above(q["series"], q["threshold"], when, hourly[q["series"]])
    except Exception as e:
        print("forecaster failed:", e)
        return None
    if p is None:
        return None
    return min(0.99, max(0.01, p if q["dir"] == "above" else 1 - p))


def lean_for(trader, q):
    if trader["name"] == BASE and trader["side"] == "both":
        return 0.0
    return trader["lean"].get(TEMPLATES[q["template"]]["series"])


# ---------------------------------------------------------------- market maker (LMSR)
def _cost(y, n):
    m = max(y, n)
    return m + B * math.log(math.exp((y - m) / B) + math.exp((n - m) / B))


def price(q):
    return 1 / (1 + math.exp((q["no"] - q["yes"]) / B))


def buy(q, side, target, budget):
    """Buy YES or NO shares until the price reaches `target` (the trader's chance) or the budget runs out."""
    y, n = q["yes"], q["no"]
    logit = math.log(target / (1 - target))
    want = (B * logit - (y - n)) if side == "yes" else ((y - n) - B * logit)
    if want <= 0 or budget <= 0.01:
        return 0.0, 0.0

    def cost(s):
        return _cost(y + s, n) - _cost(y, n) if side == "yes" else _cost(y, n + s) - _cost(y, n)
    s = want
    if cost(s) > budget:
        lo, hi = 0.0, want
        for _ in range(60):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if cost(mid) <= budget else (lo, mid)
        s = lo
    c = cost(s)
    q[side] += s
    return s, c


# ---------------------------------------------------------------- the hourly run
def _round(x, r):
    return round(round(x / r) * r, 6)


def open_question(st, key, series, today):
    t = TEMPLATES[key]
    s = series.get(t["series"]) or []
    if not s:
        return None
    last_d, last = s[-1]
    if (date.fromisoformat(today) - date.fromisoformat(last_d)).days > FRESH[t["kind"]]:
        return None
    x = _round(last * (1 + t.get("move", 0)), t["round"])
    if t["kind"] == "date":
        rd = (date.fromisoformat(today) + timedelta(t["days"])).isoformat()
        if t["who"] != "crypto":          # stocks and FRED: move a weekend resolve date to the Monday
            while date.fromisoformat(rd).weekday() >= 5:
                rd = (date.fromisoformat(rd) + timedelta(1)).isoformat()
        dd = date.fromisoformat(rd)
        nice = f"{dd:%a %b} {dd.day}"
        text = t["text"].format(x=x, d=nice)
    else:
        rd = None
        text = t["text"].format(x=x)
    st["next_id"] += 1
    q = dict(id=st["next_id"], template=key, topic=t["topic"], series=t["series"], text=text, threshold=x,
             dir=t["dir"], kind=t["kind"], opened=today, resolve_date=rd, base_date=last_d, base_value=last,
             yes=0.0, no=0.0, status="open", seen=None, positions={}, forecasts={}, history=[])
    p0 = forecast(q, s, 0.0, today)
    if p0 is None:
        st["next_id"] -= 1
        return None
    p0 = min(0.95, max(0.05, p0))
    q["yes"] = B * math.log(p0 / (1 - p0))      # opening line = the baseline chance, set by the market maker
    q["open_price"] = round(p0, 4)
    q["history"].append([today, round(p0, 4)])
    return q


def resolution(q, series):
    """(outcome, date, value) once the real number is in, else None."""
    s = series.get(q["series"]) or []
    if q["kind"] == "date":
        hit = next(((d, v) for d, v in s if d >= q["resolve_date"]), None)
    else:
        hit = next(((d, v) for d, v in s if d > q["base_date"]), None)
    if not hit:
        return None
    d, v = hit
    yes = v > q["threshold"] if q["dir"] == "above" else v < q["threshold"]
    return (1 if yes else 0), d, v


def settle(st, q, outcome, d, v, today):
    q.update(status="resolved", outcome=outcome, resolved_on=today, result_date=d, result_value=v,
             final_price=round(price(q), 4))
    scores = {}
    for who, pos in q["positions"].items():
        pay = pos["yes"] if outcome else pos["no"]
        acct = st["accounts"][who]
        acct["cash"] += pay
        acct["profit_resolved"] += pay - pos["cost"]
        scores.setdefault(who, {})["profit"] = round(pay - pos["cost"], 2)
    for who, fs in q["forecasts"].items():
        ps = [p for _, p in fs]
        brier = sum((p - outcome) ** 2 for p in ps) / len(ps)
        sc = scores.setdefault(who, {})
        sc["brier"] = round(brier, 4)
        sc["last_p"] = ps[-1]
        acct = st["accounts"].setdefault(who, _acct())
        acct["briers"].append([q["id"], round(brier, 4)])
        acct["briers"] = acct["briers"][-200:]
    q["scores"] = scores
    q.pop("positions", None)
    q.pop("forecasts", None)


def void(st, q, today):
    for who, pos in q["positions"].items():
        st["accounts"][who]["cash"] += pos["cost"]
    q.update(status="void", resolved_on=today)
    q.pop("positions", None)
    q.pop("forecasts", None)


def _acct():
    return dict(cash=START_CASH, profit_resolved=0.0, briers=[])


def run(now=None, series=None, traders=None, state=None):
    now = now or datetime.now(timezone.utc)
    today = now.date().isoformat()
    series = series if series is not None else load_series()
    traders = traders if traders is not None else load_traders()
    st = state if state is not None else (json.loads(OUT.read_text(encoding="utf-8")) if OUT.exists() else None)
    st = st or dict(version=1, started=today, next_id=0, questions=[], accounts={}, trades=[])

    # hourly BTC/ETH prices (bot/forecast_live.py keeps them fresh). Everyone forecasts and new questions are
    # priced from the latest hourly price, so the Forecaster's only edge is its volatility model, not fresher data.
    # Questions still RESOLVE from the daily closes in `series` only.
    hourly = {}
    try:
        sys.path.insert(0, str(ROOT / "bot"))
        import forecaster
        hourly = {c: forecaster.load_hourly(c) for c in ("BTC", "ETH")}
    except Exception as e:
        print("hourly prices not available:", e)
    fseries = dict(series)
    for c, h in hourly.items():
        s = series.get(c) or []
        if h and s and (now - h[-1][0]).total_seconds() < 6 * 3600 and h[-1][0].date().isoformat() > s[-1][0]:
            fseries[c] = s + [(h[-1][0].date().isoformat(), h[-1][1])]

    # 1. resolve (or void, if the data never came)
    for q in [q for q in st["questions"] if q["status"] == "open"]:
        r = resolution(q, series)
        if r:
            settle(st, q, *r, today)
        elif q["kind"] == "date" and (date.fromisoformat(today) - date.fromisoformat(q["resolve_date"])).days > 21:
            void(st, q, today)
        elif q["kind"] == "next" and (date.fromisoformat(today) - date.fromisoformat(q["opened"])).days > 75:
            void(st, q, today)

    # 2. keep one open question per template
    have = {q["template"] for q in st["questions"] if q["status"] == "open"}
    for key in TEMPLATES:
        if key not in have:
            q = open_question(st, key, fseries, today)
            if q:
                st["questions"].append(q)

    # 3. trade: each trader re-forecasts and bets once per new data point of the question's series
    #    (the BTC/ETH Forecaster works from hourly prices, so it may re-bet once per new hourly bar)
    rng = random.Random(today)                      # fair, but repeatable, order of traders each day
    for q in [q for q in st["questions"] if q["status"] == "open"]:
        s = series.get(q["series"]) or []
        latest = s[-1][0] if s else None
        h = hourly.get(q["series"]) or []
        stamp = h[-1][0].strftime("%Y-%m-%d %H:%M") if h and q["kind"] == "date" else None
        new_daily = latest is not None and latest != q.get("seen")
        new_hour = stamp is not None and stamp != q.get("seen_fc") and q["resolve_date"] >= today
        if not (new_daily or new_hour):
            continue
        if new_daily:
            q["seen"] = latest
        if new_hour:
            q["seen_fc"] = stamp
        names = sorted(traders)
        rng.shuffle(names)
        for who in names:
            if who == FORECASTER:
                p = forecaster_p(q, hourly) if new_hour else None
            else:
                tilt = lean_for(traders[who], q) if new_daily else None
                p = None if tilt is None else forecast(q, fseries.get(q["series"]) or s, tilt, today)
            if p is None:
                continue
            acct = st["accounts"].setdefault(who, _acct())
            q["forecasts"].setdefault(who, []).append([today, round(p, 4)])
            pos = q["positions"].setdefault(who, dict(yes=0.0, no=0.0, cost=0.0))
            px = price(q)
            budget = min(DAY_STAKE * min(1.0, acct["cash"] / START_CASH), Q_STAKE - pos["cost"], acct["cash"])   # smaller bets when losing
            side = "yes" if p > px + EDGE else "no" if p < px - EDGE else None
            if side:
                sh, c = buy(q, side, p, budget)
                if sh > 0.01:
                    pos[side] += sh
                    pos["cost"] += c
                    acct["cash"] -= c
                    st["trades"].append([now.strftime("%Y-%m-%d %H:%M"), q["id"], who, side, round(sh, 2),
                                         round(c, 2), round(price(q), 4)])
            if not any(pos.values()):
                q["positions"].pop(who)
        if q["history"] and q["history"][-1][0] == today:
            q["history"][-1] = [today, round(price(q), 4)]     # one point per day on the chart
        else:
            q["history"].append([today, round(price(q), 4)])
        q["history"] = q["history"][-60:]

    # 4. tidy: keep the last 150 resolved questions and 600 trades
    done = [q for q in st["questions"] if q["status"] != "open"]
    st["questions"] = [q for q in st["questions"] if q["status"] == "open"] + done[-150:]
    st["trades"] = st["trades"][-600:]
    st["updated_utc"] = now.strftime("%Y-%m-%dT%H:%M:%S+00:00")
    st["leaderboard"] = leaderboard(st, traders)
    st["traders"] = {k: dict(name=v["name"], family=v["family"], side=v["side"], note=v["note"])
                     for k, v in traders.items()}
    st["settings"] = dict(liquidity=B, start_cash=START_CASH, day_stake=DAY_STAKE, question_stake=Q_STAKE,
                          edge=EDGE, tilt=TILT)
    return st


def leaderboard(st, traders):
    base = {qid: b for qid, b in st["accounts"].get(BASE, {}).get("briers", [])}
    rows = []
    for who, a in st["accounts"].items():
        mark = 0.0
        for q in st["questions"]:
            if q["status"] == "open" and who in q.get("positions", {}):
                pos, px = q["positions"][who], price(q)
                mark += pos["yes"] * px + pos["no"] * (1 - px)
        br = [b for _, b in a["briers"]]
        shared = [(base[i], b) for i, b in a["briers"] if i in base]
        t = traders.get(who, {})
        rows.append(dict(id=who, name=t.get("name", who), family=t.get("family", ""), side=t.get("side", ""),
                         note=t.get("note", ""), cash=round(a["cash"], 2), worth=round(a["cash"] + mark, 2),
                         profit=round(a["cash"] + mark - START_CASH, 2), resolved=len(br),
                         brier=round(sum(br) / len(br), 4) if br else None,
                         vs_base=round(sum(x - y for x, y in shared) / len(shared), 4) if shared and who != BASE else None))
    rows.sort(key=lambda r: -r["worth"])
    return rows


# ---------------------------------------------------------------- vault note
def write_note(st):
    def link(r):
        return f"[[{r['note']}|{r['name']}]]" if r.get("note") else r["name"]
    lb = st["leaderboard"]
    opn = [q for q in st["questions"] if q["status"] == "open"]
    res = [q for q in st["questions"] if q["status"] == "resolved"][-15:][::-1]
    scored = [r for r in lb if r["resolved"] >= 5 and r["vs_base"] is not None]
    beat = [r for r in scored if r["vs_base"] > 0]
    L = ["---", "type: market", f"updated: {st['updated_utc']}", "---",
         "# Prediction market",
         "", "*Rewritten every hour by `bot/predict.py`: hand edits here are lost.*", "",
         "A play-money market (P$, never real money) where every research agent turns what it holds into a "
         "forecast and bets on yes/no questions about prices and the economy. The price of YES is the crowd's "
         "chance. Questions resolve from real data; agents are scored on profit and Brier score (lower is better), "
         "against a Market baseline trader that has no opinion. Page: https://michael6741.github.io/predict.html", "",
         "## What it's teaching us so far"]
    if not scored:
        L.append("- Too early: an agent needs at least 5 resolved questions before its record means anything.")
    else:
        L.append(f"- {len(beat)} of {len(scored)} agents with 5+ resolved questions forecast better than the baseline "
                 "(their holdings carried real information about the next move).")
        for r in sorted(scored, key=lambda r: -r["vs_base"])[:3]:
            L.append(f"- Best: {link(r)}: Brier {r['brier']:.3f} over {r['resolved']} questions, "
                     f"{r['vs_base']:+.3f} vs baseline.")
        for r in sorted(scored, key=lambda r: r["vs_base"])[:2]:
            L.append(f"- Worst: {link(r)}: Brier {r['brier']:.3f}, {r['vs_base']:+.3f} vs baseline.")
        L.append("- A few dozen questions is noise. Treat this as a clue for [[Ideas inbox|ideas]], never a reason "
                 "to change [[Twin Trend]] (see [[How the bot learns]]).")
    L += ["", "## Open questions", "| Question | Crowd chance of YES | Baseline at open | Resolves |", "|---|---|---|---|"]
    for q in opn:
        L.append(f"| {q['text']} | {price(q) * 100:.0f}% | {q['open_price'] * 100:.0f}% | "
                 f"{q['resolve_date'] or 'next report'} |")
    L += ["", "## Recently resolved", "| Question | Answer | Final crowd chance | Actual |", "|---|---|---|---|"]
    for q in res:
        L.append(f"| {q['text']} | {'YES' if q['outcome'] else 'NO'} | {q['final_price'] * 100:.0f}% | "
                 f"{q['result_value']:,.2f} on {q['result_date']} |")
    if not res:
        L.append("| (none yet) | | | |")
    L += ["", "## Leaderboard (top 10 by money)", "| Trader | Money | Profit | Resolved | Brier | vs baseline |",
          "|---|---|---|---|---|---|"]
    for r in lb[:10]:
        b = "" if r["brier"] is None else format(r["brier"], ".3f")
        vb = "" if r["vs_base"] is None else format(r["vs_base"], "+.3f")
        L.append(f"| {link(r)} | P${r['worth']:,.0f} | {r['profit']:+,.0f} | {r['resolved']} | {b} | {vb} |")
    L += ["", "## Every agent's record",
          "Linked here so each agent's memory note shows it: " +
          " · ".join(f"[[{r['note']}]]" for r in lb if r.get("note")), "",
          "## How it works",
          f"- Market maker: LMSR with liquidity {B:.0f}; it opens each question at the baseline chance.",
          f"- Each trader starts with P${START_CASH:,.0f}, bets at most P${DAY_STAKE:.0f} per question per new data "
          f"point (less once it has lost money) and P${Q_STAKE:.0f} per question, and only when its chance differs from the price by {EDGE * 100:.0f}+ points.",
          f"- An agent holding the asset leans its expected move up by {TILT} standard deviations; one in cash leans down. "
          "Stock agents lean by how much of their money is in stocks (and the opposite way on the VIX).",
          "- The [[BTC and ETH forecaster]] doesn't lean on holdings: it prices BTC/ETH questions from hourly volatility "
          "(see [[Forecast lab (Dec 2026)]]) and may re-bet once per new hourly price. Everyone forecasts from the latest hourly price.",
          "- Mikey's own bets live in his browser on the Predictions page, and never move these prices.",
          "", "See also: [[Home]] · [[Agent leaderboard]] · [[Feed]]", ""]
    NOTE.parent.mkdir(parents=True, exist_ok=True)
    NOTE.write_text("\n".join(L), encoding="utf-8")


def main():
    st = run()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(st, separators=(",", ":")), encoding="utf-8")
    write_note(st)
    o = sum(q["status"] == "open" for q in st["questions"])
    r = sum(q["status"] == "resolved" for q in st["questions"])
    print(f"prediction market: {o} open, {r} resolved, {len(st['accounts'])} traders, {len(st['trades'])} trades logged")


if __name__ == "__main__":
    main()
