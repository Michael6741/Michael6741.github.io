"""The agents: all 20 methods from the strategy shootout, each running its own paper account.

Every hourly run, each agent:
  - recomputes its signal from the full daily history (data/history/), using the settings the
    shootout picked on 2011-2018 data only
  - on a new daily close, "trades" its own $10,000 paper account to its target, with the same fees
    and slippage as the bot (a 2% minimum move stops tiny daily trades)
  - re-prices its account at live prices

Its memory is written to the Obsidian vault (vault/Agents/<name> agent.md) once per close, and the
website reads data/agents.json. Agents are a live experiment and a source of ideas. They never touch
the real bot, which only trades Twin Trend (see vault/Rules/How the bot learns.md).
"""
import json
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import pandas as pd
import requests

import engine as E

START_CAPITAL = 10_000
MIN_MOVE = 0.02
COST = E.FEE + E.SLIP_MAJOR


# ---------- the 20 methods (same rules as the shootout, settings it picked) ----------
def _w(close, btc, eth=None):
    w = pd.DataFrame(0.0, index=close.index, columns=["BTC", "ETH"])
    w["BTC"] = pd.Series(btc, index=close.index).astype(float).fillna(0).clip(0, 1)
    if eth is not None:
        w["ETH"] = pd.Series(eth, index=close.index).astype(float).fillna(0).clip(0, 1)
    return w


def hold_until(entry, exit_):
    st, out = 0, np.zeros(len(entry))
    e, x = entry.fillna(False).values, exit_.fillna(False).values
    for i in range(len(e)):
        if st == 0 and e[i]:
            st = 1
        elif st == 1 and x[i]:
            st = 0
        out[i] = st
    return pd.Series(out, index=entry.index)


def rsi(px, n):
    d = px.diff(); up = d.clip(lower=0).ewm(alpha=1 / n).mean(); dn = (-d.clip(upper=0)).ewm(alpha=1 / n).mean()
    return 100 - 100 / (1 + up / dn)


P = lambda c: c["BTC"]


def sma_filter(c, o, n): p = P(c); return _w(c, p > p.rolling(n).mean())
def ma_cross(c, o, fast, slow): p = P(c); return _w(c, p.rolling(fast).mean() > p.rolling(slow).mean())
def donchian(c, o, entry, exit): p = P(c); return _w(c, hold_until(p >= p.rolling(entry).max(), p <= p.rolling(exit).min()))
def ts_momentum(c, o, lookback): p = P(c); return _w(c, p / p.shift(lookback) - 1 > 0)
def trend_vote(c, o, lengths): p = P(c); return _w(c, sum((p > p.rolling(n).mean()).astype(float) for n in lengths) / len(lengths))


def macd(c, o, fast, slow, signal):
    p = P(c); m = p.ewm(span=fast).mean() - p.ewm(span=slow).mean()
    return _w(c, m > m.ewm(span=signal).mean())


def kama(c, o, er_n, slow, fast=2):
    p = P(c).values; n = len(p); k = np.full(n, np.nan)
    fs, ss = 2 / (fast + 1), 2 / (slow + 1)
    for i in range(er_n, n):
        ch = abs(p[i] - p[i - er_n]); vol = np.sum(np.abs(np.diff(p[i - er_n:i + 1])))
        er = ch / vol if vol > 0 else 0; sc = (er * (fs - ss) + ss) ** 2
        k[i] = p[i] if np.isnan(k[i - 1]) else k[i - 1] + sc * (p[i] - k[i - 1])
    return _w(c, pd.Series(p > k, index=c.index))


def rsi_dip(c, o, n, buy, sell=70, trend=200):
    p = P(c); r = rsi(p, n); up = p > p.rolling(trend).mean()
    return _w(c, hold_until((r < buy) & up, (r > sell) | ~up))


def bollinger(c, o, n, k):
    p = P(c); m = p.rolling(n).mean(); s = p.rolling(n).std()
    return _w(c, hold_until(p < m - k * s, p > m))


def deep_dip(c, o, dd, hold):
    p = P(c); draw = p / p.rolling(365, min_periods=60).max() - 1
    return _w(c, (draw < -dd).astype(float).rolling(hold, min_periods=1).max())


def vol_target(c, o, tv):
    p = P(c); rv = p.pct_change(fill_method=None).ewm(span=30).std() * np.sqrt(365)
    return _w(c, (tv / rv).clip(upper=1))


def low_vol(c, o, mult, n):
    p = P(c); rv = p.pct_change(fill_method=None).rolling(n).std()
    return _w(c, rv < rv.rolling(365, min_periods=180).median() * mult)


def no_sunday(c, o):
    nxt = (c.index + pd.Timedelta(days=1)).dayofweek          # decided at today's close, held tomorrow
    return _w(c, pd.Series(nxt != 6, index=c.index))


DAYSETS = {"weekdays": {0, 1, 2, 3, 4}, "weekend": {5, 6}, "mon_thu": {0, 1, 2, 3}, "no_sunday": {0, 1, 2, 3, 4, 5},
           "fri_sun": {4, 5, 6}}


def weekday(c, o, days):
    nxt = (c.index + pd.Timedelta(days=1)).dayofweek
    return _w(c, pd.Series([d in DAYSETS[days] for d in nxt], index=c.index))


HALVINGS = pd.to_datetime(["2012-11-28", "2016-07-09", "2020-05-11", "2024-04-20", "2028-04-15"])


def halving(c, o, before, after):
    on = pd.Series(False, index=c.index)
    for h in HALVINGS:
        on |= (c.index >= h - pd.Timedelta(days=before)) & (c.index <= h + pd.Timedelta(days=after))
    return _w(c, on)


def turn_of_month(c, o, k):
    nxt = c.index + pd.Timedelta(days=1)
    return _w(c, pd.Series((nxt.day <= k) | (nxt.day > nxt.days_in_month - k), index=c.index))


def _need(o, col):
    if o is None or col not in o or o[col].dropna().empty:
        return None
    return o[col]


def mvrv(c, o, hi, lo):
    m = _need(o, "CapMVRVCur")
    return None if m is None else _w(c, hold_until(m < lo, m > hi).reindex(c.index).ffill(limit=3))


def addresses(c, o, fast, slow):
    a = _need(o, "AdrActCnt")
    return None if a is None else _w(c, (a.rolling(fast).mean() > a.rolling(slow).mean()).reindex(c.index).ffill(limit=3))


def hash_ribbon(c, o, fast, slow):
    h = _need(o, "HashRate")
    return None if h is None else _w(c, (h.rolling(fast).mean() > h.rolling(slow).mean()).reindex(c.index).ffill(limit=3))


def exchange_flow(c, o, n):
    i, x = _need(o, "FlowInExUSD"), _need(o, "FlowOutExUSD")
    return None if i is None or x is None else _w(c, ((x - i).rolling(n).sum() > 0).reindex(c.index).ffill(limit=3))


def eth_btc(c, o, lookback):
    mb = c["BTC"] / c["BTC"].shift(lookback); me = c["ETH"] / c["ETH"].shift(lookback)
    eth = (me > mb) & me.notna()
    return _w(c, ~eth, eth)


# name (matches vault/Strategies/Shootout/<name>.md): function, settings, family, one-line rule
AGENTS = {
    "Moving-average filter": (sma_filter, dict(n=20), "Trend", "Holds BTC while it is above its 20-day average."),
    "Moving-average crossover": (ma_cross, dict(fast=10, slow=50), "Trend", "Holds BTC while its 10-day average is above its 50-day average."),
    "Donchian breakout": (donchian, dict(entry=100, exit=20), "Trend", "Buys BTC on a 100-day high, sells on a 20-day low. (Was 20/10 until Dec 2026: the simulation lab found the fast version failed in made-up markets, and the slower one also did better on real 2019-2026 data.)"),
    "Time-series momentum": (ts_momentum, dict(lookback=14), "Trend", "Holds BTC while it is up over the last 14 days."),
    "Multi-length trend vote": (trend_vote, dict(lengths=(10, 20, 50)), "Trend", "Holds a third of the account in BTC for each of its 10, 20 and 50-day averages it is above."),
    "MACD": (macd, dict(fast=12, slow=26, signal=9), "Trend", "Holds BTC while the MACD line (12/26) is above its 9-day signal line."),
    "Adaptive moving average (KAMA)": (kama, dict(er_n=20, slow=30), "Trend", "Holds BTC while it is above an average that speeds up in trends and slows in chop."),
    "RSI dip-buying in uptrends": (rsi_dip, dict(n=14, buy=40), "Mean reversion", "Buys BTC when 14-day RSI drops below 40 while above its 200-day average; sells when RSI tops 70."),
    "Bollinger band reversion": (bollinger, dict(n=20, k=2.5), "Mean reversion", "Buys BTC 2.5 standard deviations below its 20-day average, sells back at the average."),
    "Buy after deep crashes": (deep_dip, dict(dd=0.3, hold=365), "Mean reversion", "Buys BTC after a 30% fall from its 1-year high and holds for a year."),
    "Volatility targeting": (vol_target, dict(tv=0.3), "Volatility", "Always in BTC, sized to about 30% yearly volatility."),
    "Low-volatility regime": (low_vol, dict(mult=1.2, n=30), "Volatility", "Holds BTC only when 30-day volatility is below 1.2x its 1-year median."),
    "Day-of-week": (no_sunday, dict(), "Calendar", "Holds BTC every day except Sunday."),
    "Halving cycle": (halving, dict(before=365, after=365), "Calendar", "Holds BTC from a year before to a year after each halving."),
    "Turn of the month": (turn_of_month, dict(k=10), "Calendar", "Holds BTC in the first and last 10 days of each month."),
    "MVRV valuation bands": (mvrv, dict(hi=3.5, lo=1.0), "On-chain", "Buys BTC when market value falls below its realized value (MVRV under 1), sells above 3.5."),
    "Active-address momentum": (addresses, dict(fast=30, slow=90), "On-chain", "Holds BTC while 30-day active addresses are above their 90-day average."),
    "Hash-rate ribbon": (hash_ribbon, dict(fast=14, slow=60), "On-chain", "Holds BTC while 14-day hash rate is above its 60-day average."),
    "Exchange net flows": (exchange_flow, dict(n=90), "On-chain", "Holds BTC while more money left exchanges than arrived over 90 days."),
    "ETH-BTC rotation": (eth_btc, dict(lookback=30), "Cross-asset", "Holds whichever of BTC or ETH rose more over the last 30 days."),
}


# Settings each agent may choose from when it re-tunes itself (see bot/tradedb.py and smart_pick()).
GRIDS = {
    "Moving-average filter": (sma_filter, [dict(n=n) for n in (5, 10, 15, 20, 30, 40, 50, 60, 75, 100, 125, 150, 200, 250, 300)]),
    "Moving-average crossover": (ma_cross, [dict(fast=f, slow=s) for f in (5, 10, 20, 30, 50) for s in (20, 30, 50, 100, 150, 200) if f < s]),
    "Donchian breakout": (donchian, [dict(entry=a, exit=b) for a in (10, 20, 30, 50, 100, 200) for b in (5, 10, 20, 50) if b < a]),
    "Time-series momentum": (ts_momentum, [dict(lookback=l) for l in (7, 14, 21, 30, 45, 60, 90, 120, 180, 270, 365)]),
    "Multi-length trend vote": (trend_vote, [dict(lengths=l) for l in ((10, 20, 50), (20, 50, 100), (20, 50, 100, 200), (50, 100, 200),
                                                                        (10, 30, 90), (30, 60, 120, 240), (50, 100, 150, 200, 300), (5, 10, 20))]),
    "MACD": (macd, [dict(fast=a, slow=b, signal=c) for a, b, c in ((5, 35, 5), (8, 17, 9), (12, 26, 9), (24, 52, 18), (50, 100, 30))]),
    "Adaptive moving average (KAMA)": (kama, [dict(er_n=e, slow=s) for e in (10, 20, 40) for s in (30, 60, 100)]),
    "RSI dip-buying in uptrends": (rsi_dip, [dict(n=n, buy=b) for n in (2, 7, 14) for b in (10, 20, 30, 40)]),
    "Bollinger band reversion": (bollinger, [dict(n=n, k=k) for n in (10, 20, 50) for k in (1.5, 2.0, 2.5, 3.0)]),
    "Buy after deep crashes": (deep_dip, [dict(dd=d, hold=h) for d in (0.2, 0.3, 0.5, 0.7) for h in (90, 180, 365, 730)]),
    "Volatility targeting": (vol_target, [dict(tv=t) for t in (0.2, 0.3, 0.4, 0.6, 0.8, 1.0)]),
    "Low-volatility regime": (low_vol, [dict(mult=m, n=n) for m in (0.8, 1.0, 1.2, 1.5) for n in (14, 30, 60)]),
    "Day-of-week": (weekday, [dict(days=d) for d in DAYSETS]),
    "Halving cycle": (halving, [dict(before=b, after=a) for b in (90, 180, 365) for a in (180, 365, 540, 720)]),
    "Turn of the month": (turn_of_month, [dict(k=k) for k in (2, 3, 5, 7, 10)]),
    "MVRV valuation bands": (mvrv, [dict(hi=h, lo=l) for h in (2.5, 3.0, 3.5, 4.0) for l in (0.8, 1.0, 1.5, 2.0)]),
    "Active-address momentum": (addresses, [dict(fast=f, slow=s) for f, s in ((7, 30), (14, 60), (30, 90), (60, 180), (90, 365))]),
    "Hash-rate ribbon": (hash_ribbon, [dict(fast=f, slow=s) for f, s in ((7, 30), (14, 60), (30, 60), (30, 120))]),
    "Exchange net flows": (exchange_flow, [dict(n=n) for n in (7, 14, 30, 60, 90, 180)]),
    "ETH-BTC rotation": (eth_btc, [dict(lookback=l) for l in (7, 14, 30, 60, 90, 180)]),
}
OVERLAYS = ("none", "trend200", "vol40", "both")


def overlay(w, close, kind, coin="BTC"):
    """Optional add-ons an agent can learn: only hold while the coin is above its 200-day average
    (trend200), size positions to ~40% yearly volatility (vol40), or both."""
    if kind == "none":
        return w
    w = w.copy()
    for c in w.columns:
        p = close[c] if c in close else None
        if p is None or p.isna().all():
            continue
        if kind in ("trend200", "both"):
            w[c] = w[c] * (p > p.rolling(200).mean()).astype(float)
        if kind in ("vol40", "both"):
            rv = p.pct_change(fill_method=None).ewm(span=30).std() * np.sqrt(365)
            w[c] = w[c] * (0.4 / rv).clip(upper=1).fillna(0)
    return w


def era_cost(index, coin="BTC", mult=1.0):
    """Fee + slippage per side by era (early exchanges were thin): 0.6% before 2014, 0.3% to 2017, 0.15% after.
    Coins other than BTC pay 0.05% more."""
    c = np.where(index < pd.Timestamp("2014-01-01"), 0.006, np.where(index < pd.Timestamp("2018-01-01"), 0.003, 0.0015))
    return pd.Series((c + (0 if coin == "BTC" else 0.0005)) * mult, index=index)


def bt(w, close, mult=1.0, delay=0):
    """Daily returns after era costs; weights decided at a close are held from the next day."""
    w = w.reindex(close.index).fillna(0.0).shift(delay).fillna(0.0)
    rets = close[w.columns].pct_change(fill_method=None).fillna(0.0)
    held = w.shift(1).fillna(0.0)
    gross = (held * rets).sum(axis=1)
    drift = (held * (1 + rets)).div((1 + gross).replace(0, np.nan), axis=0).fillna(0)
    turn = (w - drift).abs()
    return gross - sum(turn[c] * era_cost(close.index, c, mult) for c in w.columns)


def sharpe(r):
    r = r.dropna()
    return float(r.mean() / r.std() * np.sqrt(365)) if len(r) > 30 and r.std() > 0 else 0.0


def perf(r):
    r = r.dropna()
    if len(r) < 30:
        return {"cagr": 0.0, "sharpe": 0.0, "max_dd": 0.0}
    eq = (1 + r).cumprod()
    return {"cagr": float(eq.iloc[-1] ** (365 / len(r)) - 1), "sharpe": sharpe(r), "max_dd": float((eq / eq.cummax() - 1).min())}


def pick_for_year(cands, year, min_days=730):
    """The (settings, overlay) with the best Sharpe on all data before `year`. cands: {key: returns}."""
    best, score = None, -9
    for k, r in cands.items():
        past = r[:f"{year - 1}-12-31"]
        past = past[past.index >= past.ne(0).idxmax()] if past.ne(0).any() else past.iloc[:0]
        if len(past) < min_days:
            continue
        sc = sharpe(past)
        if sc > score:
            best, score = k, sc
    return best


def candidates(name, close, oc=None):
    """Every (settings, overlay) the agent may choose from, as {key: (weights)}. key = (json settings, overlay)."""
    fn, grid = GRIDS[name]
    out = {}
    for kw in grid:
        w0 = fn(close, oc, **kw)
        if w0 is None:
            continue
        w0 = w0.reindex(close.index).fillna(0.0)
        for ov in OVERLAYS:
            out[(json.dumps(kw, sort_keys=True), ov)] = overlay(w0, close, ov)
    return out


def smart_weights(name, close, oc=None, start_year=2016):
    """The self-tuning agent: each January it switches to whichever settings+overlay had the best Sharpe
    on all earlier data (walk-forward, no peeking). Returns (weights, picks by year)."""
    W = candidates(name, close, oc)
    R = {k: bt(w, close) for k, w in W.items()}
    last = close.index[-1].year
    picks, parts = {}, []
    for y in range(start_year, last + 1):
        k = pick_for_year(R, y)
        if k is None:
            continue
        picks[y] = {"settings": json.loads(k[0]), "overlay": k[1]}
        parts.append(W[k][f"{y}-01-01":f"{y}-12-31"])
    w = pd.concat(parts) if parts else None
    return (w.reindex(close.index).fillna(0.0) if w is not None else None), picks


def onchain():
    """BTC on-chain metrics from Coin Metrics' free community API. Returns None when unreachable or stale."""
    out = {}
    start = (pd.Timestamp.now(tz="UTC") - pd.Timedelta(days=500)).strftime("%Y-%m-%d")
    for m in ("CapMVRVCur", "AdrActCnt", "HashRate", "FlowInExUSD", "FlowOutExUSD"):
        try:
            r = requests.get("https://community-api.coinmetrics.io/v4/timeseries/asset-metrics", timeout=10,
                             params={"assets": "btc", "metrics": m, "frequency": "1d", "start_time": start, "page_size": 10000})
            r.raise_for_status()
            rows = r.json().get("data", [])
            s = pd.Series({pd.Timestamp(x["time"]).tz_localize(None).normalize(): float(x[m]) for x in rows if x.get(m)})
            if len(s) and (pd.Timestamp.now() - s.index.max()).days <= 7:
                out[m] = s.sort_index()
        except Exception:
            pass
    return pd.DataFrame(out) if out else None


# ---------- running ----------
def backtest(w, close):
    """Daily returns after costs (same as the shootout harness, 0.15% a side)."""
    rets = close.pct_change(fill_method=None).fillna(0.0)
    held = w.shift(1).fillna(0.0)
    gross = (held * rets).sum(axis=1)
    drift = (held * (1 + rets)).div((1 + gross).replace(0, np.nan), axis=0).fillna(0)
    return gross - (w - drift).abs().sum(axis=1) * COST


def votes(w, close, since, r=None):
    """Each 'vote' is one stretch the agent held a position (cash -> coin -> cash, or a switch between
    coins), measured after costs. Returns counts, win rate and the last few votes, for votes started on
    or after `since`. Pass `r` (the agent's backtest) to skip recomputing it."""
    r = backtest(w, close) if r is None else r
    held = w.gt(1e-9)
    state = (held["BTC"].astype(int) + 2 * held["ETH"].astype(int)).values   # 0 cash, 1 BTC, 2 ETH, 3 both
    idx = w.index
    growth = np.concatenate([[1.0], np.cumprod(1 + r.reindex(idx).fillna(0.0).values)])
    prev = np.concatenate([[0], state[:-1]])
    change = np.flatnonzero(state != prev)                      # days the holding changed
    out = []
    for k, i in enumerate(change):                              # a stretch starts at i, ends at the next change
        if state[i] == 0:
            continue
        j = change[k + 1] if k + 1 < len(change) else None
        if j is None:
            out.append((idx[i], None, float(growth[-1] / growth[i] - 1), False))
        else:
            out.append((idx[i], idx[j], float(growth[j + 1] / growth[i] - 1), True))
    openv = out[-1] if out and not out[-1][3] else None
    done = [v for v in out if v[3] and v[0] >= pd.Timestamp(since)]
    wins = [v for v in done if v[2] > 0]
    return {"votes": len(done), "wins": len(wins), "win_rate": len(wins) / len(done) if done else None,
            "avg_win": float(np.mean([v[2] for v in wins])) if wins else None,
            "avg_loss": float(np.mean([v[2] for v in done if v[2] <= 0])) if len(wins) < len(done) else None,
            "open": {"since": openv[0].strftime("%Y-%m-%d"), "ret": openv[2]} if openv else None,
            "recent": [{"in": a.strftime("%Y-%m-%d"), "out": b.strftime("%Y-%m-%d"), "ret": round(x, 4)}
                       for a, b, x, _ in done[-6:]]}


def _stats(r, w=None):
    eq = (1 + r).cumprod()
    return {"return": float(eq.iloc[-1] - 1), "max_dd": float((eq / eq.cummax() - 1).min()),
            "time_in": float((w.sum(axis=1) > 1e-9).mean()) if w is not None else float((r != 0).mean())}


def curve(r):
    """Weekly growth of $1 over the window, for sparklines."""
    eq = (1 + r).cumprod()
    return [round(float(v), 4) for v in eq.iloc[::7].tolist() + [eq.iloc[-1]]]


def last_year(w, close, full=None):
    r = (backtest(w, close) if full is None else full).iloc[-365:]
    return _stats(r, w.iloc[-365:]), curve(r)


def run(root, hist, px, close_day, research):
    """Update every agent. Returns the dict written to data/agents.json."""
    root = Path(root)
    sp = root / "paper" / "agents.json"
    state = json.loads(sp.read_text()) if sp.exists() else {}
    close = pd.DataFrame({c: hist[c] for c in ("BTC", "ETH")})
    close = close[close.index <= pd.Timestamp(close_day)]
    oc = onchain()
    now = datetime.now(timezone.utc).isoformat(timespec="seconds")
    out, trades_log = {}, []
    upf = root / "results" / "agent_upgrades.json"
    upgrades = json.loads(upf.read_text()) if upf.exists() else {}
    dbf = root / "results" / "tradedb_summary.json"
    dbs = json.loads(dbf.read_text()).get("agents", {}) if dbf.exists() else {}
    year = pd.Timestamp(close_day).year
    plan = []
    for name, (fn, kw, fam, rule) in AGENTS.items():
        st = state.setdefault(name, {"cash": START_CAPITAL, "units": {"BTC": 0.0, "ETH": 0.0}, "started": now,
                                     "last_decision_close": None, "flips": []})
        up = upgrades.get(name, {})
        smart = None
        if up.get("upgraded"):
            # self-tuning version: settings + add-on picked each January from all earlier data
            picks = st.setdefault("smart_picks", {})
            pick = picks.get(str(year)) or up.get("picks", {}).get(str(year))
            if pick is None:
                try:
                    W = candidates(name, close, oc)
                    k = pick_for_year({kk: bt(ww, close) for kk, ww in W.items()}, year)
                    pick = {"settings": json.loads(k[0]), "overlay": k[1]} if k else None
                except Exception:
                    pick = None
            if pick:
                picks[str(year)] = pick
                smart = pick
        if smart:
            w = GRIDS[name][0](close, oc, **smart["settings"])
            w = overlay(w.reindex(close.index).fillna(0.0), close, smart["overlay"]) if w is not None else None
        else:
            w = fn(close, oc, **kw)
        if smart:
            rule = (f"{rule} Self-tuning: re-picks its settings every January from the trade database; this year "
                    f"{json.dumps(smart['settings']).strip('{}').replace(chr(34), '')} with {OV.get(smart['overlay'], smart['overlay'])}.")
        plan.append((name, fam, rule, w, smart["settings"] if smart else kw, smart, up, None))
    # team agents: built from the agents above and from the newer data (see bot/team.py)
    try:
        import team as T
        T.refresh_extra()
        plan += T.live(close, upgrades)
    except Exception as e:
        print(f"team agents skipped: {e}")
    for name, fam, rule, w, settings, smart, up, extra in plan:
        st = state.setdefault(name, {"cash": START_CAPITAL, "units": {"BTC": 0.0, "ETH": 0.0}, "started": now,
                                     "last_decision_close": None, "flips": []})
        online = w is not None
        if not online:
            w = _w(close, 0.0)
        w = w.reindex(close.index).fillna(0.0)[["BTC", "ETH"]]
        target = w.iloc[-1]
        value = st["cash"] + sum(st["units"][c] * px[c] for c in ("BTC", "ETH"))
        cur = {c: st["units"][c] * px[c] / value if value else 0 for c in ("BTC", "ETH")}
        traded = []
        if st["last_decision_close"] != close_day:
            gap = sum(abs(target[c] - cur[c]) for c in ("BTC", "ETH"))
            if gap > MIN_MOVE or (target.sum() < 1e-9 and sum(cur.values()) > 1e-9):
                for c in ("BTC", "ETH"):
                    usd = (target[c] - cur[c]) * value
                    if abs(usd) < 1:
                        continue
                    fill = px[c] * (1 + COST) if usd > 0 else px[c] * (1 - COST)
                    qty = usd / px[c]
                    st["units"][c] += qty; st["cash"] -= qty * fill
                    t = {"time": now, "agent": name, "coin": c, "side": "BUY" if qty > 0 else "SELL",
                         "qty": abs(qty), "price": px[c], "fill_price": fill, "usd": abs(qty * fill)}
                    traded.append(t); trades_log.append(t)
            val_now = st["cash"] + sum(st["units"][c] * px[c] for c in ("BTC", "ETH"))
            hold_now = "+".join(c for c in ("BTC", "ETH") if target[c] > 1e-9) or "cash"
            if st.get("trip_open") and st["trip_open"]["holding"] != hold_now:
                t0 = st.pop("trip_open")
                st.setdefault("trips", []).append({"in": t0["close"], "out": close_day, "holding": t0["holding"],
                                                   "ret": round(val_now / t0["value"] - 1, 5)})
            if hold_now != "cash" and not st.get("trip_open"):
                st["trip_open"] = {"close": close_day, "holding": hold_now, "value": val_now}
            prev = st.get("signal")
            sig = "offline" if not online else ("in" if target.sum() > 1e-9 else "out")
            if prev != sig:
                st["flips"] = (st["flips"] + [{"close": close_day, "from": prev, "to": sig,
                                               "btc": round(float(close["BTC"].iloc[-1]), 2)}])[-30:]
            st["signal"] = sig
            st["last_decision_close"] = close_day
            st.setdefault("daily", []).append([close_day, round(st["cash"] + sum(st["units"][c] * px[c] for c in ("BTC", "ETH")), 2)])
            st["daily"] = st["daily"][-400:]
        value = st["cash"] + sum(st["units"][c] * px[c] for c in ("BTC", "ETH"))
        r_all = backtest(w, close)                     # one backtest per agent, shared by the summaries below
        last365, crv = last_year(w, close, r_all)
        yr_ago = (close.index[-1] - pd.Timedelta(days=365)).strftime("%Y-%m-%d")
        v365, v19 = votes(w, close, yr_ago, r_all), votes(w, close, "2019-01-01", r_all)
        live = st.get("trips", [])
        res = research.get(name, {})
        out[name] = {"family": fam, "rule": rule, "settings": settings, "online": online, "team": extra,
                     "smart": smart, "upgrade": {k: up.get(k) for k in ("upgraded", "original", "smart", "overlay_years")} if up else None,
                     "db": {k: v for k, v in (dbs.get(name) or {}).items() if k not in ("by_coin",)} or None, "signal": st["signal"],
                     "target": {c: round(float(target[c]), 4) for c in ("BTC", "ETH")},
                     "value": round(value, 2), "return": value / START_CAPITAL - 1, "started": st["started"],
                     "flips": st["flips"][-5:],
                     "last365": last365, "curve": crv, "research": res, "traded_now": bool(traded),
                     "votes_365": v365, "votes_2019": v19,
                     "votes_live": {"votes": len(live), "wins": sum(1 for t in live if t["ret"] > 0),
                                    "open": st.get("trip_open")}}
    sp.parent.mkdir(parents=True, exist_ok=True)
    sp.write_text(json.dumps(state, indent=1, default=float))
    if trades_log:
        tf = root / "paper" / "agent_trades.csv"
        pd.DataFrame(trades_log).to_csv(tf, mode="a", header=not tf.exists(), index=False)
    dbt = json.loads(dbf.read_text()) if dbf.exists() else {}
    return {"updated_utc": now, "close": close_day, "onchain_online": oc is not None, "agents": out,
            "db": {k: dbt.get(k) for k in ("rows", "completed", "coins", "first", "last")},
            "twin_oos": upgrades.get("_twin"), "hold_oos": upgrades.get("_hold"), "lab": _lab(root)}


def _lab(root):
    """Team research results for the website (bot/team.py), without the bulky per-year picks."""
    f = Path(root) / "results" / "team_research.json"
    if not f.exists():
        return None
    j = json.loads(f.read_text())
    j["agents"] = {n: {k: v for k, v in a.items() if k not in ("picks", "now")} for n, a in j.get("agents", {}).items()}
    j.pop("sources", None)
    return j


# ---------- vault ----------
def _p(x, signed=True):
    return "n/a" if x is None else (f"{x:+.1%}" if signed else f"{x:.0%}")


def _votes(v):
    if not v["votes"]:
        return "no completed votes" + (f" (holding since {v['open']['since']}, {_p(v['open']['ret'])})" if v.get("open") else "")
    s = f"**{v['wins']} of {v['votes']}** made money ({v['win_rate']:.0%})"
    if v.get("avg_win") is not None:
        s += f", average win {_p(v['avg_win'])}"
    if v.get("avg_loss") is not None:
        s += f", average loss {_p(v['avg_loss'])}"
    return s


OV = {"none": "no add-on", "trend200": "only above the 200-day average", "vol40": "volatility sizing", "both": "200-day filter + volatility sizing"}


def _smart_section(a):
    u = a.get("upgrade")
    if not u:
        return ""
    o, s = u["original"]["base"], u["smart"]["base"]
    line = lambda x: f"{_p(x['cagr'])}/yr, Sharpe {x['sharpe']:.2f}, worst drop {_p(x['max_dd'])}"
    if u.get("upgraded"):
        sm = a.get("smart") or {}
        head = (f"**Upgraded: this agent now re-tunes itself every January** from all earlier trades in the [[Trade database]]. "
                f"This year it uses `{json.dumps(sm.get('settings'))}` with {OV.get(sm.get('overlay'), sm.get('overlay'))}.")
    else:
        head = "Its self-tuning version didn't clear the bar, so it keeps its original settings."
    return (f"## Smarter version ([[Smarter agents]])\n{head}\n- Original, 2019 on: {line(o)}\n- Self-tuning, 2019 on: {line(s)}\n\n")


def _db_section(a):
    d = a.get("db")
    if not d:
        return ""
    g = lambda k, x: (d.get(k, {}).get(x) or {}).get("win_rate")
    best = d.get("best_settings") or []
    b = best[0] if best else None
    return (f"## What the [[Trade database]] says\n"
            f"- {d['all']['votes']:,} simulated trades across all its settings and coins; {_p(d['all']['win_rate'], False)} made money, median trade {_p(d['all'].get('median'))}\n"
            f"- Won {_p(g('by_regime', 'bull'), False)} of trades started in a [[Bull market]] vs {_p(g('by_regime', 'bear'), False)} in a [[Bear market]]\n"
            f"- Calm markets {_p(g('by_vol', 'calm'), False)} vs wild markets {_p(g('by_vol', 'wild'), False)} ([[Volatility]])\n"
            f"- Far above the [[50-day moving average]] {_p(g('by_trend', 'far above'), False)} vs far below {_p(g('by_trend', 'far below'), False)}\n"
            + (f"- Best setting by average trade (100+ trades, gains capped at 200%): `{b['settings']}` with {OV.get(b['overlay'], b['overlay'])}, "
               f"average {_p(b['avg'])}, {_p(b['win_rate'], False)} won, {b['votes']:.0f} trades\n" if b else "")
            + "\n")


def _team_section(a):
    t = a.get("team")
    if t is None:
        return ""
    out = "## Team details ([[Team agents]])\n"
    if t.get("mood"):
        out += f"- Market mood today: **{t['mood']}** ([[Market regime|market mood]])\n"
    if t.get("members"):
        out += "- Following now: " + ", ".join(f"[[{n} agent|{n}]]" + (f" ({v:.0%})" if v != 1 else "") for n, v in t["members"].items()) + "\n"
    if t.get("agree"):
        out += f"- Trend agents agreeing: BTC {t['agree']['BTC']:.0%}, ETH {t['agree']['ETH']:.0%}\n"
    if t.get("fng_now") is not None:
        out += f"- [[Fear and Greed index]] now: {t['fng_now']} (data to {t['data_last']})\n"
    if t.get("funding_now") is not None:
        out += f"- BTC [[Funding rates|funding rate]] now: {t['funding_now'] * 100:.4f}% per 8 hours (data to {t['data_last']})\n"
    if t.get("test"):
        tw = t.get("twin") or {}
        tb = lambda k, x: f"{(x or {}).get(k, {}).get('sharpe', 0):.2f}"
        out += (f"\n### Tested from {t.get('oos_start') or '2019-01-01'} vs [[Twin Trend]] ([[Walk-forward test]])\n"
                f"| | This agent | Twin Trend |\n|---|---|---|\n"
                f"| Sharpe, normal costs | {tb('base', t['test'])} | {tb('base', tw) if tw else 'see [[Team agents]]'} |\n"
                f"| Sharpe, triple costs | {tb('cost3', t['test'])} | {tb('cost3', tw) if tw else ''} |\n"
                f"| Sharpe, a day late | {tb('late', t['test'])} | {tb('late', tw) if tw else ''} |\n"
                f"| Worst drop | {_p(t['test']['base']['max_dd'])} | {_p(tw['base']['max_dd']) if tw else ''} |\n\n"
                + ("**Beat Twin Trend on every test.** It still needs a review before the bot would switch.\n" if t.get("beats_twin")
                   else "Did not beat Twin Trend, so the bot does not use it.\n"))
    return out + "\n"


FAMILY_LESSONS = {
    "Trend": ["Lesson - Trend following works in crypto", "Lesson - Extra stops added little to a trend filter", "Lesson - Self-tuning rarely beats good fixed settings"],
    "Mean reversion": ["Lesson - Buying dips failed", "Lesson - Fees eat fast trading"],
    "Volatility": ["Lesson - Volatility sizing was the most useful add-on", "Lesson - Calm markets were better to hold"],
    "Calendar": ["Lesson - Calendar effects are noise", "Lesson - Few independent cases"],
    "On-chain": ["Lesson - Great backtests can be fake", "Lesson - Few independent cases"],
    "Cross-asset": ["Lesson - Everything is correlated in a crash", "Lesson - Altcoins fall harder"],
    "Team": ["Lesson - Combining agents did not beat Twin Trend", "Lesson - Simpler beat fancier"],
    "New data": ["Lesson - Combining agents did not beat Twin Trend", "Lesson - Similar past days were a coin flip"],
    "Candidate": ["Lesson - Cycle timing cut drawdowns but cost return", "Lesson - Few independent cases"],
    "Simulation-tested": ["Lesson - One history is one roll of the dice", "Lesson - Slow trend rules survive more worlds"],
}
STRATEGY_NOTE = {"Twin Trend + halving filter": "Halving cycle as a filter"}


def _research_section(vault, name, family):
    """What the vault's research says about this agent: every research, review, idea or lesson note that links to
    it (found fresh each time, so new research shows up by itself), plus the core lessons for its family."""
    v = Path(vault)
    targets = {name, f"{name} agent", STRATEGY_NOTE.get(name, name)}
    found = []
    for folder in ("Research", "Reviews", "Ideas", "Lessons", "Database", "Predictions"):
        for f in sorted((v / folder).glob("*.md")):
            text = f.read_text(errors="ignore")
            if any(f"[[{t}]]" in text or f"[[{t}|" in text or f"[[{t}\\|" in text for t in targets):
                found.append(f.stem)
    fam = [n for n in FAMILY_LESSONS.get(family, []) if (v / "Lessons" / f"{n}.md").exists() and n not in found]
    fnd = f"Findings - {name}"
    db = [fnd] if (v / "Findings" / f"{fnd}.md").exists() else []
    if not (found or fam or db):
        return ""
    out = "## What the research says\n"
    if found:
        out += "Notes about this agent: " + " · ".join(f"[[{n}]]" for n in found) + "\n"
    if db:
        out += f"Trade database: [[{fnd}]]\n"
    if fam:
        out += f"Lessons for {family.lower()} methods: " + " · ".join(f"[[{n}]]" for n in fam) + "\n"
    return out + "\n"


def write_vault(vault, data, bot):
    """One memory note per agent + a leaderboard. Called once per daily close."""
    d = Path(vault) / "Agents"
    d.mkdir(parents=True, exist_ok=True)
    ag = data["agents"]
    for name, a in ag.items():
        res = a["research"]
        flips = "\n".join(f"| {f['close']} | {f['from'] or 'start'} → {f['to']} | ${f['btc']:,.0f} |" for f in reversed(a["flips"])) \
            or "| | No signal changes yet | |"
        sig = {"in": "invested", "out": "in cash", "offline": "offline (no live data)"}[a["signal"]]
        tgt = ", ".join(f"{c} {v:.0%}" for c, v in a["target"].items() if v > 0) or "all cash"
        tags = ["agent", a["family"].lower().replace(" ", "-"), a["signal"]]
        offline = ("\n> This agent needs data that is not reachable right now (funding rates or the Fear & Greed index), so it sits in "
                   "cash until it is. See [[Team agents]].\n" if not a["online"] and a.get("team") is not None else
                   "\n> This agent needs on-chain data. The free Coin Metrics feed it was tested on stopped updating, so it "
                   "sits in cash until a live source works. See [[On-chain data]] and [[Paid on-chain data for MVRV]].\n"
                   if not a["online"] else "")
        team = _team_section(a)
        (d / f"{name} agent.md").write_text(f"""---
type: agent
family: "{a['family']}"
signal: "{a['signal']}"
paper_value: {a['value']}
paper_return: {a['return']:.4f}
last_365d_return: {a['last365']['return']:.4f}
tests_passed: {res.get('passes', 'n/a')}
smart: "{'yes' if a.get('smart') else 'no'}"
db_trades: {(a.get('db') or {}).get('all', {}).get('votes', 0)}
db_win_rate: {round((a.get('db') or {}).get('all', {}).get('win_rate') or 0, 3)}
updated: "{data['updated_utc'][:16].replace('T', ' ')} UTC"
tags: [{', '.join(tags)}]
---
# {name} agent

> Written by the bot once per daily close. Paper money only; this agent never trades for the real bot.
{offline}
**Rule:** {a['rule']} Strategy note: [[{STRATEGY_NOTE.get(name, name)}]]

## Right now ({data['close']} close)
- Signal: **{sig}** ({tgt})
- Paper account: ${a['value']:,.2f} from ${START_CAPITAL:,} ({_p(a['return'])}) since {a['started'][:10]}
- Same rules over the last 365 days, after costs: {_p(a['last365']['return'])}, worst drop {_p(a['last365']['max_dd'])}, invested {_p(a['last365']['time_in'], False)} of days

{_research_section(vault, name, a['family'])}{_smart_section(a)}{_db_section(a)}## Votes that made money
Each vote is one stretch holding a position, from buying to selling, after costs.
- Last 365 days: {_votes(a['votes_365'])}
- Since 2019: {_votes(a['votes_2019'])}
- Live paper: {a['votes_live']['wins']} of {a['votes_live']['votes']} closed votes made money{' (one open since ' + a['votes_live']['open']['close'] + ')' if a['votes_live'].get('open') else ''}

{team or f'''## From the research ([[Strategy shootout (Dec 2026)]])
- Passed {res.get('passes', '?')} of 6 tests · 2019-2026: {_p(res.get('oos_CAGR'))}/yr, Sharpe {res.get('oos_Sharpe', 0):.2f}, worst drop {_p(res.get('oos_MaxDD'))}
'''}
## Signal changes (memory)
| Close | Change | BTC price |
|---|---|---|
{flips}

Family: [[{ {'Trend': 'Trend following', 'Mean reversion': 'Mean reversion', 'Volatility': 'Volatility', 'Calendar': 'Seasonality', 'On-chain': 'On-chain data', 'Cross-asset': 'ETH-BTC ratio', 'Team': 'Team agents', 'New data': 'Team agents', 'Candidate': 'Halving cycle as a filter', 'Simulation-tested': 'Simulation lab (Dec 2026)'}.get(a['family'], 'Team agents') }]] · Compare: [[Twin Trend]] · All agents: [[Agent leaderboard]] · Today: [[{data['close']}]]
""")
    rows = sorted(ag.items(), key=lambda kv: -kv[1]["last365"]["return"])
    lines = "\n".join(f"| [[{n} agent\\|{n}]] | {a['family']} | {a['signal']} | {a['votes_365']['wins']}/{a['votes_365']['votes']} | {_p(a['return'])} | {_p(a['last365']['return'])} | "
                      f"{_p(a['last365']['max_dd'])} | {(str(a['research'].get('passes', '?')) + '/6') if not a.get('team') else ('beat Twin Trend' if a['team'].get('beats_twin') else 'lost to Twin Trend')} |" for n, a in rows)
    (d / "Agent leaderboard.md").write_text(f"""---
type: index
updated: "{data['updated_utc'][:16].replace('T', ' ')} UTC"
tags: [agent, hub]
---
# Agent leaderboard

All 20 methods from the [[Strategy shootout (Dec 2026)]], plus six newer [[Team agents]], trade their own $10,000 paper account every day. They're a live experiment: the real bot only follows [[Twin Trend]], and an agent only gets near it through a tested review ([[How the bot learns]]).

**[[Twin Trend]] (the bot):** paper account ${bot['value']:,.2f} ({_p(bot['return'])}).

| Agent | Family | Signal | Winning votes (365d) | Paper since start | Last 365 days (sim.) | Worst drop (365d) | Tests passed |
|---|---|---|---|---|---|---|---|
{lines}

"Last 365 days" replays each agent's exact rules over the past year with costs, so it means something from day one; "paper since start" is the live record. A year is short: don't crown a winner from this table alone ([[Lesson - Few independent cases]], [[Overfitting]]).

Website: https://michael6741.github.io/agents.html
""")
