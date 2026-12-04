"""The stock agents: each is a rule that turns past prices into target weights.

Every agent has a small grid of settings. The learning step (stocks_learn.py) picks settings
walk-forward (only with data before the year it trades) and never sees the future.
"""
import itertools
from pathlib import Path
import numpy as np, pandas as pd
from stocks_engine import rebal_dates

SECTORS = ["XLB", "XLE", "XLF", "XLI", "XLK", "XLP", "XLU", "XLV", "XLY"]
NOT_STOCKS = {"SPY", "QQQ", "IWM", "EFA", "EEM", "AGG", "IEF", "TLT", "SHY", "GLD", "BIL", "VNQ", "DBC", "SSO", "BTC", *SECTORS}
# agents the champion review skips: they hold something the Alpaca stock trader can't buy
RESEARCH_ONLY = {"btc"}
# agents found by the simulation lab (bot/simlab.py), on paper trial: also skipped by the champion review, so
# the Alpaca stock trader can't switch to them until the owner says yes
ON_TRIAL = {"brake", "alarms"}
ROOT = Path(__file__).resolve().parent.parent


def _w(dates, cols):
    return pd.DataFrame(0.0, index=dates, columns=cols)


def _above(m, t, ma):
    s = m.px[t]
    return s > s.rolling(ma, min_periods=ma).mean()


def _stock_scores(m, dates, score, top, filt, need_up=False):
    """Pick the top-N S&P 500 members on each date by score; optional SPY trend switch."""
    px = m.ffpx
    elig = m.cached(("elig", tuple(dates)), lambda: m.member_mask(dates)) & px.loc[dates].notna() & (px.loc[dates] >= 5)
    elig.loc[:, elig.columns.isin(list(NOT_STOCKS))] = False
    s = score.loc[dates].where(elig)
    if need_up:
        up = m.cached(("up200",), lambda: px > px.rolling(200, min_periods=200).mean())
        s = s.where(up.loc[dates])
    rank = s.rank(axis=1, ascending=False, method="first")
    W = (rank <= top).astype(float)
    W = W.div(W.sum(axis=1).replace(0, np.nan), axis=0).fillna(0)
    if filt:
        W = W.mul(_above(m, "SPY", filt).loc[dates].astype(float), axis=0)
    return W


def _vol(m, n):
    return m.cached(("vol", n), lambda: m.ret.rolling(n, min_periods=int(n * .8)).std() * np.sqrt(252))


def _mom(m, lb, skip=21):
    return m.cached(("mom", lb, skip), lambda: m.ffpx.shift(skip) / m.ffpx.shift(lb) - 1)


# ---------------- agents ----------------
def spy_hold(m):
    d = rebal_dates(m.dates, "M"); W = _w(d, ["SPY"]); W["SPY"] = 1.0; return W


def trend_switch(m, ma, freq):
    d = rebal_dates(m.dates, freq); W = _w(d, ["SPY"])
    W["SPY"] = _above(m, "SPY", ma).loc[d].astype(float); return W


def nasdaq_trend(m, ma):
    d = rebal_dates(m.dates, "W"); W = _w(d, ["QQQ"])
    W["QQQ"] = _above(m, "QQQ", ma).loc[d].astype(float); return W


def calm(m, n, vw, filt):
    d = rebal_dates(m.dates, "M")
    return _stock_scores(m, d, -_vol(m, vw).where(_mom(m, 252).notna()), n, filt)


def momentum(m, n, lb, filt):
    d = rebal_dates(m.dates, "M")
    return _stock_scores(m, d, _mom(m, lb), n, filt)


def steady_momentum(m, n, lb, filt):
    d = rebal_dates(m.dates, "M")
    return _stock_scores(m, d, _mom(m, lb) / _vol(m, 252), n, filt, need_up=True)


def mom_calm(m, n, filt):
    d = rebal_dates(m.dates, "M")
    mo = _mom(m, 252).loc[d].rank(axis=1, pct=True); ca = (-_vol(m, 252)).loc[d].rank(axis=1, pct=True)
    score = pd.DataFrame(np.nan, index=m.dates, columns=m.px.columns)
    score.loc[d] = (mo + ca) / 2
    return _stock_scores(m, d, score, n, filt)


def dip_buyer(m, n, lb):
    d = rebal_dates(m.dates, "W")
    drop = -(m.ffpx / m.ffpx.shift(lb) - 1)
    return _stock_scores(m, d, drop, n, 0, need_up=True)


def equal_weight(m, filt):
    d = rebal_dates(m.dates, "M")
    return _stock_scores(m, d, m.ffpx * 0 + 1, 10_000, filt)


def sectors(m, k, lb):
    d = rebal_dates(m.dates, "M")
    mo = (m.ffpx[SECTORS] / m.ffpx[SECTORS].shift(lb) - 1).loc[d]
    cash = (m.cash / m.cash.shift(lb) - 1).loc[d]
    rank = mo.rank(axis=1, ascending=False, method="first")
    W = ((rank <= k) & mo.gt(cash, axis=0)).astype(float) / k
    return W


def dual_momentum(m, lb):
    d = rebal_dates(m.dates, "M")
    mo = (m.ffpx[["SPY", "EFA"]] / m.ffpx[["SPY", "EFA"]].shift(lb) - 1).loc[d].fillna(-9)
    cash = (m.cash / m.cash.shift(lb) - 1).loc[d]
    W = _w(d, ["SPY", "EFA", "AGG"])
    best = mo.idxmax(axis=1); ok = mo.max(axis=1) > cash
    for t in ["SPY", "EFA"]:
        W[t] = ((best == t) & ok).astype(float)
    W["AGG"] = (~ok).astype(float)
    return W


def all_weather(m, win, trend):
    d = rebal_dates(m.dates, "M"); a = ["SPY", "TLT", "GLD", "IEF"]
    iv = 1 / m.ret[a].rolling(win, min_periods=int(win * .8)).std().loc[d]
    W = iv.div(iv.sum(axis=1), axis=0)
    if trend:
        W = W * pd.DataFrame({t: _above(m, t, 200).loc[d] for t in a}).astype(float)
    return W.fillna(0)


def stock_twin(m, ma, vt):
    """Twin Trend's idea on stocks: S&P 500 + Nasdaq 100, each only above its moving average,
    sized to a volatility target, tilted 75/25 toward whichever is stronger lately."""
    d = rebal_dates(m.dates, "W"); a = ["SPY", "QQQ"]
    up = pd.DataFrame({t: _above(m, t, ma).loc[d] for t in a}).astype(float)
    rel = (m.ffpx["QQQ"] / m.ffpx["SPY"]); tilt_q = (rel > rel.rolling(50).mean()).loc[d]
    base = pd.DataFrame({"SPY": np.where(tilt_q, .25, .75), "QQQ": np.where(tilt_q, .75, .25)}, index=d)
    W = base * up
    pv = (m.ret[a].fillna(0) @ np.array([.5, .5])).rolling(60).std().loc[d] * np.sqrt(252)
    scale = (vt / pv).clip(upper=1.0).fillna(0)
    W = W.mul(scale, axis=0)
    return W


def unemployment(m):
    """US unemployment rate as it was KNOWN on each trading day: a month's figure counts from 40 days after
    the first of that month (it is published in the first week of the next month). Long history from
    data/extra/research/fred.csv, newest months from the research crawler's data/feed/economy.csv."""
    def load():
        parts = []
        f = ROOT / "data" / "extra" / "research" / "fred.csv"
        if f.exists():
            parts.append(pd.read_csv(f, parse_dates=["date"], index_col="date")["UNRATE"].dropna())
        e = ROOT / "data" / "feed" / "economy.csv"
        if e.exists():
            x = pd.read_csv(e, parse_dates=["date"])
            x = x[x["series"] == "UNRATE"]
            parts.append(pd.Series(pd.to_numeric(x["value"], errors="coerce").values, index=x["date"]).dropna())
        if not parts:
            return pd.Series(np.nan, index=m.dates)
        s = pd.concat(parts)
        s = s[~s.index.duplicated(keep="last")].sort_index()
        s.index = s.index + pd.Timedelta(days=40)
        return s.reindex(m.dates.union(s.index)).ffill().reindex(m.dates)
    return m.cached(("unrate",), load)


def jobs_trend(m, ma, u, lev):
    """Leave the S&P 500 only when BOTH its price is below its moving average AND unemployment is above
    its own average of the last u trading days (jobs getting worse). Otherwise hold it, optionally scaled up
    with the 2x fund (lev=1.5 -> half SPY, half SSO)."""
    d = rebal_dates(m.dates, "W")
    une = unemployment(m)
    weak = (une > une.rolling(u, min_periods=u // 2).mean()).loc[d]
    on = (_above(m, "SPY", ma).loc[d] | ~weak).astype(float)
    on[une.loc[d].isna()] = 1.0                       # no jobs data -> just hold the market
    W = _w(d, ["SPY", "SSO"])
    W["SPY"] = on * (2 - lev)
    W["SSO"] = on * (lev - 1)
    return W


def _latch(enter, exit_, start=1.0):
    """1 after an enter signal, 0 after an exit signal, unchanged otherwise (enter wins a tie), as in simlab."""
    mark = pd.Series(np.where(enter, 1.0, np.where(exit_, 0.0, np.nan)), index=enter.index)
    return mark.ffill().fillna(start)


def crash_brake(m, ma, u, drop, vol):
    """Jobs + trend, plus a fast exit for crashes too quick for monthly jobs data (like March 2020): sell when
    the S&P 500 fell more than `drop` in 20 trading days while its volatility is above `vol`; buy back once it
    is above its 50-day average again. Found in the Dec 2026 simulation lab; decided every trading day."""
    d = rebal_dates(m.dates, "D")
    une = unemployment(m)
    weak = une > une.rolling(u, min_periods=u // 2).mean()
    px, r = m.ffpx["SPY"], m.ret["SPY"]
    base = _above(m, "SPY", ma) | ~weak
    panic = (px / px.shift(20) - 1 < -drop) & (r.rolling(20).std() * np.sqrt(252) > vol)
    safe = _latch(_above(m, "SPY", 50), panic)
    on = (base & (safe > 0)).astype(float)            # no jobs data -> base is "in" (as in jobs_trend)
    W = _w(d, ["SPY"]); W["SPY"] = on.loc[d]
    return W


def two_alarms(m, ma, u, vol):
    """Steps out of the S&P 500 only when at least two of three alarms ring: price below its moving average,
    unemployment rising, 20-day volatility above `vol`. The most robust stock rule in the simulation lab."""
    d = rebal_dates(m.dates, "D")
    une = unemployment(m)
    weak = (une > une.rolling(u, min_periods=u // 2).mean()).astype(int)
    hot = (m.ret["SPY"].rolling(21).std() * np.sqrt(252) > vol).astype(int)
    alarms = (~_above(m, "SPY", ma)).astype(int) + weak + hot
    W = _w(d, ["SPY"]); W["SPY"] = (alarms < 2).astype(float).loc[d]
    return W


def btc_sleeve(m, sleeve, ma):
    """The S&P 500 with a small slice in Bitcoin, held only while Bitcoin is above its moving average
    (that slice sits in T-bills otherwise). Rebalanced monthly; the trend check runs weekly."""
    d = rebal_dates(m.dates, "W")
    on = _above(m, "BTC", ma).loc[d].astype(float)
    W = _w(d, ["SPY", "BTC"])
    W["SPY"] = 1 - sleeve
    W["BTC"] = sleeve * on
    return W


AGENTS = {
    # key: (name, function, settings grid, family, plain rule)
    "spy": ("S&P 500 buy and hold", spy_hold, {}, "Benchmark",
            "Always holds the S&P 500 (SPY). The bar every other agent has to beat."),
    "trend": ("S&P 500 trend switch", trend_switch, {"ma": [100, 150, 200, 250], "freq": ["W", "M"]}, "Trend",
              "Holds the S&P 500 while it is above its moving average, T-bills when below."),
    "nasdaq": ("Nasdaq trend switch", nasdaq_trend, {"ma": [100, 200]}, "Trend",
               "Holds the Nasdaq 100 (QQQ) while it is above its moving average, T-bills when below."),
    "twin": ("Stock Twin Trend", stock_twin, {"ma": [50, 100, 200], "vt": [0.12, 0.18]}, "Trend",
             "The crypto bot's Twin Trend rule moved to stocks: S&P 500 + Nasdaq 100, trend filter, volatility target, 75/25 tilt."),
    "calm": ("Calm Compounder", calm, {"n": [25, 50, 100], "vw": [126, 252], "filt": [0, 200]}, "Low volatility",
             "Buys the calmest S&P 500 stocks (lowest volatility) each month; optional S&P trend switch to T-bills."),
    "mom": ("Momentum leaders", momentum, {"n": [10, 25, 50], "lb": [126, 252], "filt": [0, 200]}, "Momentum",
            "Buys the S&P 500 stocks that rose most over the last 6 or 12 months (skipping the last month)."),
    "steady": ("Steady momentum", steady_momentum, {"n": [25, 50], "lb": [126, 252], "filt": [0, 200]}, "Momentum",
               "Momentum per unit of risk: best smooth risers that are above their 200-day average."),
    "momcalm": ("Momentum + calm blend", mom_calm, {"n": [25, 50], "filt": [0, 200]}, "Momentum",
                "Ranks stocks half on 12-month momentum, half on calmness; buys the best mix."),
    "dip": ("Dip buyer", dip_buyer, {"n": [10, 20], "lb": [5, 10]}, "Mean reversion",
            "Each week buys S&P 500 stocks in an uptrend that fell the most over the last 1-2 weeks."),
    "ew": ("Equal-weight S&P 500", equal_weight, {"filt": [0, 200]}, "Benchmark",
           "Owns every S&P 500 member in equal amounts; optional trend switch."),
    "sectors": ("Sector rotation", sectors, {"k": [2, 3, 4], "lb": [63, 126, 252]}, "Rotation",
                "Holds the 2-4 strongest of 9 sector funds, only those beating T-bills."),
    "dual": ("Dual momentum", dual_momentum, {"lb": [126, 189, 252]}, "Rotation",
             "US stocks or international stocks, whichever is stronger, or bonds when neither beats T-bills."),
    "jobs": ("Jobs + trend", jobs_trend, {"ma": [150, 200, 250], "u": [126, 252, 365], "lev": [1.0]}, "Macro",
             "Holds the S&P 500, stepping into T-bills only when its price is below its moving average AND "
             "unemployment is rising. Found in the Dec 2026 'beat the S&P 500' study (1990-2026 test)."),
    "jobs2": ("Jobs + trend 1.5x", jobs_trend, {"ma": [150, 200, 250], "u": [126, 252, 365], "lev": [1.5]}, "Macro",
              "Jobs + trend, scaled to the market's own swings with a 2x S&P 500 fund (half SPY, half SSO when in). "
              "The only stock rule that beat the S&P 500 on return AND risk in the 1990-2026 test."),
    "btc": ("S&P 500 + Bitcoin trend slice", btc_sleeve, {"sleeve": [0.05, 0.10, 0.15], "ma": [100, 200]}, "Cross-asset",
            "Holds the S&P 500 with 5-15% in Bitcoin while Bitcoin is above its moving average (T-bills otherwise). "
            "Research only: never the champion, because the stock trader can't buy Bitcoin."),
    "brake": ("Jobs + trend + crash brake", crash_brake, {"ma": [200, 250], "u": [126, 252], "drop": [0.08, 0.10], "vol": [0.30]}, "Simulation-tested",
              "Jobs + trend, plus a fast exit when the S&P 500 drops 8-10% in four weeks with volatility above 30%; back in above "
              "its 50-day average. Beat buying and holding on risk in 88% of reshuffled histories and 74% of made-up economies, "
              "then beat both the market and Jobs + trend on risk in real 1990-2026 data it never saw. Paper trial only."),
    "alarms": ("Two of three alarms", two_alarms, {"ma": [200, 250], "u": [126], "vol": [0.20, 0.25]}, "Simulation-tested",
               "Holds the S&P 500 unless two of three alarms ring: price below its moving average, unemployment rising, "
               "volatility above 20-25%. The steadiest rule across simulated economies (smallest drops); trails the market "
               "on return. Paper trial only."),
    "allw": ("All-weather mix", all_weather, {"win": [63, 126], "trend": [0, 1]}, "Diversified",
             "Stocks, long bonds, gold and medium bonds sized so each carries equal risk; optional trend filter."),
}


def grid(key):
    g = AGENTS[key][2]
    if not g:
        return [{}]
    ks = list(g)
    return [dict(zip(ks, v)) for v in itertools.product(*(g[k] for k in ks))]


def label(params):
    return ",".join(f"{k}={v}" for k, v in params.items()) or "default"
