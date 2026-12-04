"""Team agents: methods that combine the 20 agents, plus agents built on the newer data
(funding rates, Fear & Greed, on-chain) and a 4-hour test.

  - Team vote          every month, back the agents with the best Sharpe over the past year,
                       weighted by that Sharpe (only agents with a positive record get a say)
  - Market mood switch each January, learn which agents did best in bull, bear and sideways
                       markets (earlier years only); each day, follow the agents that suit today's mood
  - Majority vote      one agent, one vote: hold a coin only while 70%+ of the trend/volatility agents do
  - Stablecoin trend   trend-following, only while stablecoin supply is growing (DefiLlama)
  - Conviction sizing  hold BTC and ETH in proportion to how many of the 7 trend agents agree,
                       sized to ~40% yearly volatility (more agreement = bigger position)
  - Funding-rate guard trend-following, but step aside when perpetual-futures funding is in the top
                       10% of the past year (crowded longs often unwind)
  - Fear & Greed       buy in extreme fear, sell in extreme greed (contrarian)
  - Fear & Greed trend trend-following, but only while the crowd is not in extreme greed

Everything is walk-forward (no peeking) and judged on 2019 onwards against Twin Trend with the same
stress tests as the agent upgrades: normal costs, triple costs and trading one day late.
Run:  python3 bot/team.py     -> results/team_research.json and vault notes
"""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import agents as A  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
EXTRA = ROOT / "data" / "extra"
OOS = "2019-01-01"
TREND = [n for n, v in A.AGENTS.items() if v[2] == "Trend"]
ONCHAIN = {n for n, v in A.AGENTS.items() if v[2] == "On-chain"}
MOODS = ("bull", "bear", "sideways")


# ---------- data ----------
def _csv(name, col):
    p = EXTRA / name
    if not p.exists():
        return None
    s = pd.read_csv(p, parse_dates=[0], index_col=0)[col]
    s.index = s.index.normalize()
    return s[~s.index.duplicated(keep="last")].sort_index()


def fear_greed():
    return _csv("fear_greed.csv", "fng")


def funding(coin="BTC"):
    """Daily average 8-hour funding rate. Deribit has the longest history; Kraken/Binance fill gaps."""
    parts = [s for s in (_csv(f"funding_{x}_{coin}.csv", "funding_8h") for x in ("deribit", "binance", "kraken")) if s is not None]
    if not parts:
        return None
    s = parts[0]
    for p in parts[1:]:
        s = s.combine_first(p)
    return s


# ---------- members ----------
def member_weights(close, oc=None, upgrades=None):
    """Each agent's weights as it actually trades: the self-tuning version (yearly picks) when upgraded,
    otherwise the original settings. On-chain agents are left out when there is no on-chain data."""
    upgrades = upgrades or {}
    out = {}
    for name, (fn, kw, fam, rule) in A.AGENTS.items():
        if name in ONCHAIN and oc is None:
            continue
        w = fn(close, oc, **kw)
        if w is None:
            continue
        w = w.reindex(close.index).fillna(0.0)
        up = upgrades.get(name, {})
        if up.get("upgraded"):
            for y, p in up.get("picks", {}).items():
                ws = A.GRIDS[name][0](close, oc, **p["settings"])
                if ws is None:
                    continue
                ws = A.overlay(ws.reindex(close.index).fillna(0.0), close, p["overlay"])
                w.loc[f"{y}-01-01":f"{y}-12-31"] = ws.loc[f"{y}-01-01":f"{y}-12-31"]
        out[name] = w[["BTC", "ETH"]]
    return out


def _blend(members, alloc):
    """alloc: DataFrame (date x agent) of shares that sum to <= 1."""
    w = pd.DataFrame(0.0, index=alloc.index, columns=["BTC", "ETH"])
    for n, m in members.items():
        if n in alloc:
            w = w + m.reindex(alloc.index).fillna(0.0).mul(alloc[n], axis=0)
    return w.clip(0, 1)


# ---------- team agents ----------
def team_vote(members, close, top=8, look=365):
    R = pd.DataFrame({n: A.bt(w, close) for n, w in members.items()})
    sh = (R.rolling(look, min_periods=look // 2).mean() / R.rolling(look, min_periods=look // 2).std()) * np.sqrt(365)
    me = sh.resample("ME").last()                                   # scored at each month's last close
    rank = me.rank(axis=1, ascending=False)
    score = me.where((rank <= top) & (me > 0), 0.0)
    share = score.div(score.sum(axis=1).replace(0, np.nan), axis=0).fillna(0.0)
    share = share.reindex(close.index, method="ffill").shift(1).fillna(0.0)   # used from the next day
    return _blend(members, share), share


def mood(close):
    """Bull: BTC above a rising 200-day average. Bear: below a falling one. Otherwise sideways."""
    p = close["BTC"]
    ma = p.rolling(200).mean()
    up = ma > ma.shift(20)
    m = pd.Series("sideways", index=p.index)
    m[(p > ma) & up] = "bull"
    m[(p < ma) & ~up] = "bear"
    m[ma.isna()] = "sideways"
    return m


def mood_switch(members, close, top=3, start_year=2016, min_days=120):
    R = pd.DataFrame({n: A.bt(w, close) for n, w in members.items()})
    md = mood(close)
    held_mood = md.shift(1)                                         # return on day t comes from the mood at t-1
    share = pd.DataFrame(0.0, index=close.index, columns=R.columns)
    picks = {}
    for y in range(start_year, close.index[-1].year + 1):
        past = R[:f"{y - 1}-12-31"]
        pm = held_mood.reindex(past.index)
        picks[y] = {}
        for g in MOODS:
            sub = past[pm == g]
            sub = sub.loc[:, sub.ne(0).sum() >= min_days // 2]
            if len(sub) < min_days:
                picks[y][g] = []
                continue
            s = (sub.mean() / sub.std() * np.sqrt(365)).dropna().sort_values(ascending=False)
            picks[y][g] = [n for n, v in s.head(top).items() if v > 0]
        yr = close.index[(close.index.year == y)]
        for g in MOODS:
            days = yr[md.reindex(yr).values == g]
            for n in picks[y][g]:
                share.loc[days, n] = 1 / len(picks[y][g])
    return _blend(members, share), {str(k): v for k, v in picks.items()}


def majority_vote(members, close, share=0.7, tv=0.4, families=("Trend", "Volatility")):
    """One agent, one vote, no chasing last year's winners: hold a coin (half the account each, sized to
    about 40% yearly volatility) only while at least 70% of the trend and volatility agents hold it.
    Settings picked on 2015-2018; on 2019 onward it beat the old Team vote on risk (Sharpe 1.11 vs 0.95,
    worst drop -23% vs -45%) but made less (16%/yr vs 30%) and did not beat Twin Trend."""
    voters = [n for n in members if A.AGENTS.get(n, (None, None, ""))[2] in families]
    w = pd.DataFrame(0.0, index=close.index, columns=["BTC", "ETH"])
    agree = {}
    for coin in ("BTC", "ETH"):
        yes = pd.DataFrame({n: members[n][coin].reindex(close.index).fillna(0.0).gt(1e-9) for n in voters}).mean(axis=1)
        rv = close[coin].pct_change(fill_method=None).ewm(span=30).std() * np.sqrt(365)
        w[coin] = (0.5 * (yes >= share) * (tv / rv).clip(upper=1)).fillna(0.0)
        agree[coin] = yes
    return w, agree, voters


def stablecoins():
    p = EXTRA / "research" / "stablecoins.csv"
    if not p.exists():
        return None
    s = pd.read_csv(p, parse_dates=[0], index_col=0)["stablecoin_usd"]
    s.index = s.index.normalize()
    return s[s > 0].sort_index()


def stablecoin_trend(close, st, n=50, g=60):
    """Hold BTC above its n-day average, but only while the dollars parked in stablecoins grew over g days."""
    if st is None:
        return None
    p = close["BTC"]
    s = st.reindex(close.index).ffill(limit=3)
    on = (p > p.rolling(n).mean()) & (s.pct_change(g, fill_method=None) > 0).fillna(False)
    on[s.isna()] = False
    return A._w(close, on)


def _as_btc(close, coin):
    return pd.DataFrame({"BTC": close[coin], "ETH": np.nan}, index=close.index)


def conviction(close, tv=0.4):
    w = pd.DataFrame(0.0, index=close.index, columns=["BTC", "ETH"])
    agree = {}
    for coin in ("BTC", "ETH"):
        c = _as_btc(close, coin)
        votes = [A.AGENTS[n][0](c, None, **A.AGENTS[n][1])["BTC"] for n in TREND]
        a = sum(v.gt(0).astype(float) for v in votes) / len(votes)
        rv = close[coin].pct_change(fill_method=None).ewm(span=30).std() * np.sqrt(365)
        w[coin] = (0.5 * a * (tv / rv).clip(upper=1)).fillna(0.0)
        agree[coin] = a
    return w, agree


def funding_guard(close, fund, n=50, q=0.9):
    """Hold BTC above its n-day average unless the week's funding is in the top (1-q) of the past year."""
    if fund is None:
        return None
    p = close["BTC"]
    f = fund.reindex(close.index).ffill(limit=3)
    f7 = f.rolling(7, min_periods=5).mean()
    hot = f7 > f7.rolling(365, min_periods=180).quantile(q)
    on = (p > p.rolling(n).mean()) & ~hot.fillna(False)
    on[f.isna()] = False                                           # no funding data -> no trade
    return A._w(close, on)


def fng_contrarian(close, fng, buy=25, sell=75):
    if fng is None:
        return None
    f = fng.reindex(close.index).ffill(limit=3)
    f7 = f.rolling(7, min_periods=3).mean()
    on = A.hold_until(f7 < buy, f7 > sell)
    on[f.isna()] = 0
    return A._w(close, on)


def fng_trend(close, fng, n=50, greed=80):
    if fng is None:
        return None
    p = close["BTC"]
    f = fng.reindex(close.index).ffill(limit=3)
    on = (p > p.rolling(n).mean()) & (f.rolling(7, min_periods=3).mean() < greed)
    on[f.isna()] = False
    return A._w(close, on)


# ---------- scoring ----------
def score(w, close, start=OOS, end=None):
    cols = [c for c in ("BTC", "ETH") if c in w]
    return {lab: A.perf(A.bt(w[cols], close[cols], m, d)[start:end]) for lab, m, d in (("base", 1, 0), ("cost3", 3, 0), ("late", 1, 1))}


def beats(s, ref):
    """Same rule the real bot uses for any change: better Sharpe by 0.10, drawdown no more than 5 points
    deeper, and still better with triple costs and when trading a day late."""
    return bool(s["base"]["sharpe"] >= ref["base"]["sharpe"] + 0.10 and s["base"]["max_dd"] >= ref["base"]["max_dd"] - 0.05
                and s["cost3"]["sharpe"] > ref["cost3"]["sharpe"] and s["late"]["sharpe"] > ref["late"]["sharpe"])


def twin(close):
    import strategy as ST
    return ST.target_weights(close[["BTC", "ETH"]])[["BTC", "ETH"]].fillna(0.0)


# ---------- 4-hour test ----------
def four_hour():
    """Trend agents on 4-hour bars vs the same agents on daily bars, both after costs (0.15% a side),
    2019 onwards. Lengths are scaled so a 20-day average becomes a 120-bar (20 x 6) average, and a
    faster version uses a quarter of that."""
    bars = {}
    for c in ("BTC", "ETH"):
        p = EXTRA / f"{c}_4h.csv"
        if p.exists():
            bars[c] = pd.read_csv(p, parse_dates=["time"], index_col="time")["close"]
    if "BTC" not in bars:
        return None
    px4 = pd.DataFrame(bars).sort_index()
    px4 = px4[px4.index >= "2018-01-01"]
    daily = px4.resample("D").last()
    cost = 0.0015

    def run(w, px, per_year):
        w = w["BTC"]
        r = px["BTC"].pct_change(fill_method=None).fillna(0)
        held = w.shift(1).fillna(0)
        net = held * r - (w - w.shift(1).fillna(0)).abs() * cost
        net = net[OOS:]
        eq = (1 + net).cumprod()
        yrs = len(net) / per_year
        return {"cagr": float(eq.iloc[-1] ** (1 / yrs) - 1), "sharpe": float(net.mean() / net.std() * np.sqrt(per_year)),
                "max_dd": float((eq / eq.cummax() - 1).min()), "trades_per_year": float((w.diff().abs() > 0).sum() / (len(w) / per_year))}

    tests = {"Moving-average filter (20 days)": lambda p, k: (p > p.rolling(int(20 * k)).mean()),
             "Moving-average filter (50 days)": lambda p, k: (p > p.rolling(int(50 * k)).mean()),
             "Time-series momentum (14 days)": lambda p, k: (p / p.shift(int(14 * k)) - 1 > 0),
             "Donchian breakout (20/10 days)": lambda p, k: pd.Series(A.hold_until(p >= p.rolling(int(20 * k)).max(), p <= p.rolling(int(10 * k)).min()).values, index=p.index),
             "MACD (12/26/9)": lambda p, k: (p.ewm(span=12 * k).mean() - p.ewm(span=26 * k).mean()) > (p.ewm(span=12 * k).mean() - p.ewm(span=26 * k).mean()).ewm(span=9 * k).mean()}
    out = {}
    for name, f in tests.items():
        d = f(daily["BTC"], 1).astype(float)
        h = f(px4["BTC"], 6).astype(float)
        hf = f(px4["BTC"], 1.5).astype(float)                       # same number of bars as daily = 4x faster
        out[name] = {"daily": run(d.to_frame("BTC"), daily, 365), "4h": run(h.to_frame("BTC"), px4, 365 * 6),
                     "4h_fast": run(hf.to_frame("BTC"), px4, 365 * 6)}
        print(f"4h  {name:34s} daily {out[name]['daily']['sharpe']:.2f}  4h {out[name]['4h']['sharpe']:.2f}  4h fast {out[name]['4h_fast']['sharpe']:.2f}")
    return {"first": str(px4.index[0])[:10], "last": str(px4.index[-1])[:10], "tests": out}


# ---------- live (hourly run) ----------
RULES = {
    "Team vote": ("Team", "Each month, follows the 8 agents with the best Sharpe over the past year, weighted by that Sharpe."),
    "Market mood switch": ("Team", "Each January, learns which 3 agents did best in bull, bear and sideways markets; each day follows the ones that suit today's mood."),
    "Majority vote": ("Team", "Holds BTC and ETH (half each, sized to about 40% yearly volatility) only while at least 70% of the trend and volatility agents agree. One agent, one vote: no chasing last year's winners."),
    "Stablecoin liquidity trend": ("New data", "Holds BTC above its 50-day average, but only while the money parked in stablecoins has grown over the last 60 days (DefiLlama)."),
    "Conviction sizing": ("Team", "Holds BTC and ETH in proportion to how many of the 7 trend agents agree, sized to about 40% yearly volatility."),
    "Funding-rate guard": ("New data", "Holds BTC above its 50-day average, but steps aside when futures funding is in the top 10% of the past year."),
    "Fear & Greed contrarian": ("New data", "Buys BTC when the Fear & Greed index (7-day average) is below 25 and sells above 75."),
    "Fear & Greed trend": ("New data", "Holds BTC above its 50-day average unless the Fear & Greed index (7-day average) is 80 or higher."),
    "Twin Trend, bigger risk budget": ("Simulation-tested", "Twin Trend's exact rules with a 100% volatility budget instead of 40%, so it holds full positions far more often. In 800 simulated crypto histories it beat holding BTC on risk in 99% of them and made about twice Twin Trend's return, but fell more than 60% at some point in about two out of three of them (Twin Trend: about 1 in 14). The aggressive option."),
    "Twin Trend + bubble brake": ("Simulation-tested", "Twin Trend with a slower 100-day trend, holding only half its position while BTC is more than 3x its 200-day average (blow-off tops end in crashes). Smallest drops of any rule in the simulation lab and in 2019-2026."),
    "Twin Trend + halving filter": ("Candidate", "Twin Trend's exact rules, but holds only half its position from 540 days after each halving until the next one. Cleared the bar in the Dec 2026 ideas review; running here as a live test before the owner decides."),
}


def twin_like(close, n=50, tv=0.4):
    """Twin Trend's machinery (strategies.ensemble with the 75/25 tilt and 10% trade band) at other settings."""
    import strategies as S
    return S.ensemble(close[["BTC", "ETH"]], None, syms=("BTC", "ETH"), lengths=(n,), target_vol=tv,
                      rel_tilt=True, band=0.10)[["BTC", "ETH"]].fillna(0.0)


def bubble_brake(close, n=100, stretch=3.0, cut=0.5):
    """Twin-like weights, cut to `cut` while BTC is more than `stretch` times its 200-day average (bot/simlab.py)."""
    p = close["BTC"]
    return twin_like(close, n).mul(np.where(p > stretch * p.rolling(200).mean(), cut, 1.0), axis=0)


def halving_filter(tw, start=540, cut=0.5):
    """Twin Trend weights, cut to `cut` from `start` days after each halving until the next (see bot/review_ideas.py)."""
    since = pd.Series(np.nan, index=tw.index)
    for h in A.HALVINGS:
        since[tw.index >= h] = (tw.index[tw.index >= h] - h).days
    return tw.mul(np.where(since >= start, cut, 1.0), axis=0)


def _append(name, col, s):
    if s is None or not len(s):
        return
    p = EXTRA / name
    old = pd.read_csv(p, parse_dates=[0], index_col=0)[col] if p.exists() else pd.Series(dtype=float)
    new = s.combine_first(old) if len(old) else s
    new = new.sort_index()
    new[new.index < pd.Timestamp.now().normalize()].rename(col).to_csv(p, index_label="date")


def refresh_extra():
    """Add the last few weeks of Fear & Greed and funding data (best effort; works on GitHub's runners)."""
    import time
    import requests
    EXTRA.mkdir(parents=True, exist_ok=True)
    ua = {"User-Agent": "Mozilla/5.0 (research bot)"}
    try:
        r = requests.get("https://api.alternative.me/fng/", params={"limit": 30}, headers=ua, timeout=10)
        r.raise_for_status()
        _append("fear_greed.csv", "fng", pd.Series({pd.Timestamp(int(x["timestamp"]), unit="s").normalize(): int(x["value"])
                                                    for x in r.json()["data"]}))
    except Exception:
        pass
    for coin in ("BTC", "ETH"):
        try:
            end = int(time.time() * 1000)
            r = requests.get("https://www.deribit.com/api/v2/public/get_funding_rate_history", headers=ua, timeout=10,
                             params={"instrument_name": f"{coin}-PERPETUAL", "start_timestamp": end - 20 * 86400000, "end_timestamp": end})
            r.raise_for_status()
            s = pd.Series({pd.Timestamp(x["timestamp"], unit="ms"): x["interest_8h"] for x in r.json()["result"]})
            _append(f"funding_deribit_{coin}.csv", "funding_8h", s.resample("D").mean().dropna())
        except Exception:
            pass


def live(close, upgrades):
    """Weights for the team agents, in the shape agents.run() uses."""
    rf = ROOT / "results" / "team_research.json"
    rj = json.loads(rf.read_text()) if rf.exists() else {}
    resr = rj.get("agents", {})
    members = member_weights(close, None, upgrades)
    out = []

    def add(name, w, settings, extra):
        fam, rule = RULES[name]
        r = resr.get(name, {})
        extra = dict(dict(test=r.get("score"), twin=r.get("twin") or rj.get("_twin"), beats_twin=r.get("beats_twin"), oos_start=r.get("oos_start")), **(extra or {}))
        out.append((name, fam, rule, w, settings, None, {}, extra))

    w, share = team_vote(members, close)
    now = share.iloc[-1]
    add("Team vote", w, {"top": 8, "lookback_days": 365},
        {"members": {k: round(float(v), 3) for k, v in now[now > 0].sort_values(ascending=False).items()}})
    w, picks = mood_switch(members, close)
    md = mood(close).iloc[-1]
    y = str(close.index[-1].year)
    add("Market mood switch", w, {"top": 3}, {"mood": md, "members": {n: 1 for n in picks.get(y, {}).get(md, [])},
                                              "picks": picks.get(y)})
    w, agree, voters = majority_vote(members, close)
    add("Majority vote", w, {"share": 0.7, "target_vol": 0.4},
        {"agree": {c: round(float(a.iloc[-1]), 3) for c, a in agree.items()}, "voters": len(voters)})
    stc = stablecoins()
    add("Stablecoin liquidity trend", stablecoin_trend(close, stc), {"n": 50, "growth_days": 60},
        {"stablecoins_now": float(stc.iloc[-1]) if stc is not None else None,
         "data_last": str(stc.index[-1])[:10] if stc is not None else None})
    w, agree = conviction(close)
    add("Conviction sizing", w, {"target_vol": 0.4}, {"agree": {c: round(float(a.iloc[-1]), 3) for c, a in agree.items()}})
    fund, fng = funding("BTC"), fear_greed()
    add("Funding-rate guard", funding_guard(close, fund), {"n": 50, "top_share": 0.1},
        {"funding_now": float(fund.iloc[-1]) if fund is not None else None,
         "data_last": str(fund.index[-1])[:10] if fund is not None else None})
    add("Fear & Greed contrarian", fng_contrarian(close, fng), {"buy": 25, "sell": 75},
        {"fng_now": int(fng.iloc[-1]) if fng is not None else None, "data_last": str(fng.index[-1])[:10] if fng is not None else None})
    add("Fear & Greed trend", fng_trend(close, fng), {"n": 50, "greed": 80},
        {"fng_now": int(fng.iloc[-1]) if fng is not None else None, "data_last": str(fng.index[-1])[:10] if fng is not None else None})
    # winners of the simulation lab (bot/simlab.py, results/simlab.json): paper agents only
    sim = json.loads((ROOT / "results" / "simlab_agents.json").read_text()) if (ROOT / "results" / "simlab_agents.json").exists() else {}
    for name, w, settings in (("Twin Trend, bigger risk budget", twin_like(close, 50, 1.0), {"n": 50, "target_vol": 1.0}),
                              ("Twin Trend + bubble brake", bubble_brake(close), {"n": 100, "stretch": 3.0, "cut": 0.5})):
        r = sim.get(name, {})
        add(name, w, settings, {"test": r.get("score"), "twin": sim.get("_twin"), "beats_twin": r.get("beats_twin"),
                                "oos_start": "2019-01-01", "review": "2026-12-04 Simulation lab review", "sims": r.get("sims")})
    # candidate from the ideas review: tested live before any change to the real bot
    ir = ROOT / "results" / "idea_review.json"
    ij = json.loads(ir.read_text()) if ir.exists() else {}
    best = next((x for x in ij.get("ideas", {}).get("Halving cycle as a filter", []) if x["label"] == "50% of weights from day 540"), {})
    add("Twin Trend + halving filter", halving_filter(twin(close)), {"start_day": 540, "cut": 0.5},
        {"test": best.get("score"), "twin": ij.get("twin", {}).get("score"), "beats_twin": best.get("beats_twin"), "oos_start": "2019-01-01",
         "review": "2026-12-03 Ideas inbox review"})
    return out


# ---------- vault ----------
def _pc(x, signed=True):
    return "n/a" if x is None else (f"{x:+.0%}" if signed else f"{x:.0%}")


def write_vault(res, vault=ROOT / "vault"):
    vault = Path(vault)
    tw = res["_twin"]
    link = {"Team vote": "Team vote agent", "Market mood switch": "Market mood switch agent", "Conviction sizing": "Conviction sizing agent",
            "Funding-rate guard": "Funding-rate guard agent", "Fear & Greed contrarian": "Fear & Greed contrarian agent",
            "Fear & Greed trend": "Fear & Greed trend agent", "Majority vote": "Majority vote agent",
            "Stablecoin liquidity trend": "Stablecoin liquidity trend agent"}
    rows = []
    for n, a in res["agents"].items():
        nm = f"[[{link[n]}\\|{n}]]" if n in link else n
        if not a.get("online"):
            rows.append(f"| {nm} | no data | | | | | |")
            continue
        s = a["score"]
        ref = a.get("twin") or tw
        rows.append(f"| {nm}{' (from ' + a['oos_start'][:7] + ')' if a['oos_start'] != OOS else ''} | {s['base']['sharpe']:.2f} (Twin {ref['base']['sharpe']:.2f}) | "
                    f"{_pc(s['base']['cagr'])} | {_pc(s['base']['max_dd'])} | {s['cost3']['sharpe']:.2f} | {s['late']['sharpe']:.2f} | "
                    f"{'**yes**' if a['beats_twin'] else 'no'} |")
    won = [n for n, a in res["agents"].items() if a.get("beats_twin")]
    src = res.get("sources") or {}
    srcl = "\n".join(f"- {k}: " + (f"{v['rows']} days, {v['first']} to {v['last']}" if "rows" in v else f"not reachable ({v.get('error', '')[:80]})")
                      for k, v in src.items()) or "- (no download report)"
    F = res.get("four_hour")
    four = ""
    if F:
        four = "| Rule | Daily | 4-hour | 4-hour fast | Trades a year (daily / 4h / fast) |\n|---|---|---|---|---|\n" + "\n".join(
            f"| {n} | {x['daily']['sharpe']:.2f} | {x['4h']['sharpe']:.2f} | {x['4h_fast']['sharpe']:.2f} | "
            f"{x['daily']['trades_per_year']:.0f} / {x['4h']['trades_per_year']:.0f} / {x['4h_fast']['trades_per_year']:.0f} |" for n, x in F["tests"].items())
        better = [n for n, x in F["tests"].items() if x["4h"]["sharpe"] > x["daily"]["sharpe"] + 0.10]
        four += ("\n\n**Verdict:** " + (f"4-hour decisions helped {len(better)} of {len(F['tests'])} rules ({', '.join(better)}). "
                 if better else "Deciding every 4 hours did not beat deciding once a day for any rule after costs. ")
                 + "The bot keeps its once-a-day decision.")
    d = vault / "Database"
    (d / "Team agents.md").write_text(f"""---
type: research
updated: "{res['updated'][:16].replace('T', ' ')} UTC"
beat_twin_trend: {len(won)}
tags: [research, agent, team]
---
# Team agents

Eight newer agents (Dec 2026). Four combine the original 20 agents instead of reading the market themselves, and four use data the originals never had. Each runs its own $10,000 paper account like the others.

- **[[Team vote agent|Team vote]]**: each month follows the 8 agents with the best [[Sharpe ratio]] over the past year, weighted by that Sharpe.
- **[[Market mood switch agent|Market mood switch]]**: labels each day bull, bear or sideways ([[Market regime]]: BTC above or below a rising or falling 200-day average). Each January it learns which 3 agents did best in each mood, using earlier years only.
- **[[Majority vote agent|Majority vote]]**: one agent, one vote. Holds a coin only while at least 70% of the trend and volatility agents hold it, sized to 40% [[Volatility]]. Added after the [[Beat the S&P 500 study (Dec 2026)]] found that picking last year's best agents (the Team vote) did worse than counting everyone's vote equally.
- **[[Stablecoin liquidity trend agent|Stablecoin liquidity trend]]**: trend following, but only while the dollars parked in stablecoins are growing (new money waiting to buy crypto).
- **[[Conviction sizing agent|Conviction sizing]]**: the more of the 7 trend agents agree, the bigger the position ([[Position sizing]]), sized to 40% [[Volatility]].
- **[[Funding-rate guard agent|Funding-rate guard]]**: trend following that steps aside when [[Funding rates]] are in the top 10% of the past year.
- **[[Fear & Greed contrarian agent|Fear & Greed contrarian]]** and **[[Fear & Greed trend agent|Fear & Greed trend]]**: use the [[Fear and Greed index]].

## Did they beat Twin Trend? ({'yes: ' + ', '.join(won) if won else 'no'})
Tested on 2019 onwards without peeking ([[Walk-forward test]], [[Out-of-sample test]]), then with triple costs and trading a day late ([[Stress test]], [[Execution delay]]). The rule to replace [[Twin Trend]]: Sharpe at least 0.10 higher, worst drop no more than 5 points deeper, and still better in both stress tests.

| Agent | Sharpe | Per year | Worst drop | Triple costs | A day late | Beats Twin Trend? |
|---|---|---|---|---|---|---|
| [[Twin Trend]] | {tw['base']['sharpe']:.2f} | {_pc(tw['base']['cagr'])} | {_pc(tw['base']['max_dd'])} | {tw['cost3']['sharpe']:.2f} | {tw['late']['sharpe']:.2f} | |
{chr(10).join(rows)}

Rows marked "from" start when their data starts, and are compared with Twin Trend over the same dates. Variants that add a signal to Twin Trend itself were checked too; none is switched on unless it passes.

{'' if won else 'Nothing passed, so the real bot stays on Twin Trend. See [[Lesson - Combining agents did not beat Twin Trend]].'}

## Daily vs 4-hour decisions ([[Trading costs]])
{four or 'Hourly price data was not reachable, so this test did not run.'}

## Data sources (downloaded on GitHub's servers)
{srcl}

Related: [[Smarter agents]] · [[Trade database]] · [[Agent leaderboard]] · [[How the bot learns]]
""")
    c = vault / "Concepts" / "Funding rates.md"
    c.write_text("""---
type: concept
tags: [concept, data]
---
# Funding rates

Perpetual futures never expire, so exchanges keep their price near spot with a small payment every 8 hours between longs and shorts. When funding is high, longs are paying a lot to stay in: the trade is crowded, and crowded longs sometimes unwind fast. When it is negative, shorts are paying.

The [[Funding-rate guard agent]] uses it as a warning light: it follows the trend but steps aside when the week's funding is in the top 10% of the past year. Data: Deribit (since 2018), filled with Kraken Futures. Results: [[Team agents]].

Related: [[Market sentiment]] · [[Fear and Greed index]] · [[Leverage]]
""")
    l = vault / "Lessons" / "Lesson - Combining agents did not beat Twin Trend.md"
    if not won:
        best = max((a for a in res["agents"].values() if a.get("online")), key=lambda a: a["score"]["base"]["sharpe"], default=None)
        l.write_text(f"""---
type: lesson
tags: [lesson]
---
# Lesson - Combining agents did not beat Twin Trend

A team vote, a market-mood switch, conviction sizing, and new data (funding rates, Fear & Greed) all fell short of [[Twin Trend]] from 2019 on (best new idea: Sharpe {best['score']['base']['sharpe'] if best else 0:.2f} vs {tw['base']['sharpe']:.2f}). Most of the 20 agents are variations of the same trend idea, so averaging them mostly averages the same bets, and switching between them adds trading costs and lag. Twin Trend already does the useful parts (trend filter, volatility sizing, BTC/ETH tilt) in one simple rule.

Related: [[Team agents]] · [[Overfitting]] · [[Diversification]] · [[Lesson - Self-tuning rarely beats good fixed settings]] · All lessons: [[Lessons learned]]
""")
    elif l.exists():
        l.unlink()

# ---------- research run ----------
def research():
    import market as MK
    close = pd.DataFrame({c: MK.load(c) for c in ("BTC", "ETH")})
    close = close[close.index >= close["BTC"].first_valid_index()]
    upgrades = json.loads((ROOT / "results" / "agent_upgrades.json").read_text())
    oc = None              # on-chain agents stay out of the teams, so the live teams match what was tested
    members = member_weights(close, oc, upgrades)
    tw = twin(close)
    ref = score(tw, close)
    res = {"_twin": ref, "_hold": score(pd.DataFrame({"BTC": 1.0, "ETH": 0.0}, index=close.index), close),
           "agents": {}, "sources": {}}
    sp = EXTRA / "sources.json"
    if sp.exists():
        res["sources"] = json.loads(sp.read_text())

    def add(name, w, extra=None, start=OOS):
        if w is None:
            res["agents"][name] = {"online": False}
            print(f"{name:28s} no data")
            return
        s = score(w, close, start)
        ref_s = score(tw, close, start) if start != OOS else ref
        res["agents"][name] = {"online": True, "oos_start": start, "score": s, "twin": ref_s if start != OOS else None,
                               "beats_twin": beats(s, ref_s), **(extra or {})}
        print(f"{name:28s} Sharpe {s['base']['sharpe']:.2f} dd {s['base']['max_dd']:.0%} cagr {s['base']['cagr']:+.0%} "
              f"| x3 {s['cost3']['sharpe']:.2f} late {s['late']['sharpe']:.2f} | twin {ref_s['base']['sharpe']:.2f} -> {'BEATS' if beats(s, ref_s) else 'no'}")

    w, share = team_vote(members, close)
    last = share.iloc[-1]
    add("Team vote", w, {"now": {k: round(float(v), 3) for k, v in last[last > 0].sort_values(ascending=False).items()}})
    # a variant with Twin Trend as a team member
    m2 = dict(members); m2["Twin Trend"] = tw
    w2, share2 = team_vote(m2, close)
    add("Team vote + Twin Trend", w2, {"variant": True})
    w, picks = mood_switch(members, close)
    md = mood(close)
    add("Market mood switch", w, {"picks": picks, "mood_now": md.iloc[-1],
                                  "mood_days": md[OOS:].value_counts().to_dict()})
    w, agree, voters = majority_vote(members, close)
    add("Majority vote", w, {"agree_now": {c: round(float(a.iloc[-1]), 3) for c, a in agree.items()}, "voters": voters})
    stc = stablecoins()
    sts = None if stc is None else max(OOS, str(stc.index[0] + pd.Timedelta(days=90))[:10])
    add("Stablecoin liquidity trend", stablecoin_trend(close, stc), {"data_from": str(stc.index[0])[:10] if stc is not None else None}, sts or OOS)
    w, agree = conviction(close)
    add("Conviction sizing", w, {"agree_now": {c: round(float(a.iloc[-1]), 3) for c, a in agree.items()}})
    fund = funding("BTC")
    fs = None if fund is None else max(OOS, str(fund.index[0] + pd.Timedelta(days=365))[:10])
    add("Funding-rate guard", funding_guard(close, fund), {"data_from": str(fund.index[0])[:10] if fund is not None else None}, fs or OOS)
    fng = fear_greed()
    fgs = None if fng is None else max(OOS, str(fng.index[0] + pd.Timedelta(days=30))[:10])
    add("Fear & Greed contrarian", fng_contrarian(close, fng), {"data_from": str(fng.index[0])[:10] if fng is not None else None}, fgs or OOS)
    add("Fear & Greed trend", fng_trend(close, fng), {"data_from": str(fng.index[0])[:10] if fng is not None else None}, fgs or OOS)
    # do the extra signals help Twin Trend itself? (checked, never switched on without beating it)
    if fund is not None:
        f = fund.reindex(close.index).ffill(limit=3).rolling(7, min_periods=5).mean()
        hot = (f > f.rolling(365, min_periods=180).quantile(0.9)).fillna(False)
        add("Twin Trend + funding guard", tw.mul(~hot, axis=0), {"variant": True}, fs)
    if fng is not None:
        g = fng.reindex(close.index).ffill(limit=3).rolling(7, min_periods=3).mean()
        add("Twin Trend + greed guard", tw.mul(~(g >= 80), axis=0), {"variant": True}, fgs)
        add("Twin Trend + conviction", tw.mul(0.5 + 0.5 * pd.concat([conviction(close)[1]["BTC"]], axis=1).iloc[:, 0], axis=0).clip(0, 1),
            {"variant": True})
    res["four_hour"] = four_hour()
    res["updated"] = pd.Timestamp.now(tz="UTC").isoformat(timespec="seconds")
    (ROOT / "results" / "team_research.json").write_text(json.dumps(res, indent=1, default=str))
    write_vault(json.loads(json.dumps(res, default=str)))
    return res


if __name__ == "__main__":
    research()
