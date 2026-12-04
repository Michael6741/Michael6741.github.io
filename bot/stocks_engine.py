"""Shared machinery for the stock agents: load prices, simulate a strategy, score it.

How a simulated trade works (same for every agent, so they are compared fairly):
- An agent decides target weights after the close on a decision day (end of week or month).
- The trade happens at the NEXT day's close (lag=1). The "one day late" test uses lag=2.
- Between decisions the holdings drift with prices; cash earns the T-bill ETF (BIL), 0% before mid-2007.
- Every dollar bought or sold pays 0.10% (cost=0.001). The "triple costs" test uses 0.30%.
- Universe for stock-picking agents: stocks that were in the S&P 500 on the decision day.
"""
from pathlib import Path
import numpy as np, pandas as pd

ROOT = Path(__file__).resolve().parent.parent
D = ROOT / "data" / "stocks"
COST = 0.001


def load_prices():
    """Adjusted closes: frozen base file + daily returns appended since (recent_returns.csv)."""
    px = pd.read_parquet(D / "closes_base.parquet").astype("float64")
    px.index = pd.to_datetime(px.index)
    rec = D / "recent_returns.csv"
    if rec.exists() and rec.stat().st_size > 10:
        r = pd.read_csv(rec, index_col=0, parse_dates=True)
        r = r[r.index > px.index[-1]]
        if len(r):
            last = px.ffill().iloc[-1]
            grow = (1 + r.reindex(columns=px.columns.union(r.columns)).fillna(0)).cumprod()
            new = grow * last.reindex(grow.columns)
            new = new.where(r.reindex(columns=grow.columns).notna())     # no price if no trade that day
            px = pd.concat([px.reindex(columns=grow.columns), new])
    return px[px["SPY"].notna()].sort_index()


def load_members(dates):
    """For each date: the S&P 500 member list in force at the latest month-end on or before it."""
    m = pd.read_parquet(D / "sp500_members.parquet")
    m["date"] = pd.to_datetime(m["date"])
    lists = m["tickers"].str.split(",").tolist()
    pos = np.searchsorted(m["date"].values, np.asarray(dates, dtype="datetime64[ns]"), side="right") - 1
    return pd.Series([lists[max(p, 0)] for p in pos], index=dates)


def rebal_dates(idx, freq):
    """Last trading day of each week ("W") or month ("M"). The newest period counts only once it has
    ended (a Friday, or the last weekday of the month), so a half-finished month never triggers a trade."""
    if freq == "D":                      # every trading day (rules that must react to fast crashes)
        return pd.DatetimeIndex(idx)
    s = pd.Series(idx, index=idx)
    key = idx.to_period("W-FRI" if freq == "W" else "M")
    out = pd.DatetimeIndex(s.groupby(key).max().values)
    last = out[-1]
    done = last.weekday() == 4 if freq == "W" else last == last + pd.offsets.BMonthEnd(0)
    return out if done else out[:-1]


def with_sso(px, fee=0.009):
    """Add the 2x S&P 500 fund SSO: real prices where we have them, before that a model of it
    (2 x SPY's daily return, minus a day of T-bill interest and the fund's fee). The model was checked
    against the real SSO over 2010-2026: 21.4%/yr modelled vs 21.9% real, same worst drop."""
    if "SPY" not in px or "BIL" not in px:
        return px
    spy = px["SPY"].ffill()
    cash = px["BIL"].ffill()
    r_cash = cash.pct_change(fill_method=None).fillna(0)
    model = 2 * spy.pct_change(fill_method=None).fillna(0) - r_cash - fee / 252
    if "SSO" in px:
        real = px["SSO"].pct_change(fill_method=None)
        model = real.where(real.notna() & px["SSO"].shift(1).notna(), model)
    px = px.copy()
    px["SSO"] = (1 + model).cumprod() * 100
    px.loc[spy.isna(), "SSO"] = np.nan
    return px


def with_btc(px):
    """Add Bitcoin (closing price on each US trading day, from the crypto bot's data/history/BTC.csv) so the
    stock side can test a small Bitcoin slice next to the S&P 500. Agents using it are research-only."""
    f = D.parent / "history" / "BTC.csv"
    if not f.exists() or "BTC" in px:
        return px
    b = pd.read_csv(f, parse_dates=["date"], index_col="date")["close"]
    b = b[~b.index.duplicated(keep="last")].sort_index()
    px = px.copy()
    px["BTC"] = b.reindex(px.index, method="ffill", limit=4)
    return px


class Market:
    def __init__(self, px=None):
        self.px = with_btc(with_sso(load_prices() if px is None else px))
        self.dates = self.px.index
        self.ret = self.px.pct_change(fill_method=None).clip(-0.95, 3)
        self.ffpx = self.px.ffill(limit=5)
        cash = self.px["BIL"].ffill()
        self.cash = cash.fillna(cash.dropna().iloc[0])                 # flat before BIL existed
        self.members = load_members(self.dates)
        self._cache = {}

    def member_mask(self, dates):
        cols = self.px.columns
        M = pd.DataFrame(False, index=dates, columns=cols)
        for d in dates:
            M.loc[d, cols.intersection(self.members.loc[d])] = True
        return M

    def cached(self, key, fn):
        if key not in self._cache:
            self._cache[key] = fn()
        return self._cache[key]


def simulate(mkt, targets, lag=1):
    """targets: DataFrame (decision dates x tickers) of weights; leftover weight sits in cash.
    Returns (gross daily returns, daily turnover) over all market dates (NaN before the first trade)."""
    P = mkt.px.ffill().values                      # held positions keep their last price if data stops
    B = mkt.cash.values
    idx = mkt.dates
    cols = {c: i for i, c in enumerate(mkt.px.columns)}
    gross = np.full(len(idx), np.nan); turn = np.zeros(len(idx))
    pos = idx.get_indexer(targets.index) + lag
    keep = (pos >= 0) & (pos < len(idx))
    T = targets[keep]; pos = pos[keep]
    if not len(T):
        return pd.Series(gross, idx), pd.Series(turn, idx)
    prev_w = None
    for k in range(len(T)):
        e = pos[k]; e2 = pos[k + 1] if k + 1 < len(T) else len(idx) - 1
        if k + 1 < len(T) and e2 <= e: continue
        w = T.iloc[k]; w = w[w > 1e-9]
        ci = np.array([cols[c] for c in w.index], dtype=int)
        wv = w.values.astype(float)
        ok = np.isfinite(P[e, ci]) & (P[e, ci] > 0) if len(ci) else np.array([], bool)
        if len(ci) and not ok.all():
            ci, wv = ci[ok], wv[ok]
        c_w = max(0.0, 1.0 - wv.sum())
        # turnover vs drifted previous holdings
        new = dict(zip(ci, wv))
        if prev_w is None:
            turn[e] = wv.sum()
        else:
            keys = set(prev_w) | set(new)
            turn[e] = sum(abs(new.get(i, 0) - prev_w.get(i, 0)) for i in keys)
        seg = slice(e, e2 + 1)
        rel = P[seg][:, ci] / P[e, ci] if len(ci) else np.zeros((e2 - e + 1, 0))
        rel = np.where(np.isfinite(rel), rel, 1.0)
        v = rel @ wv + c_w * B[seg] / B[e]
        if prev_w is None:
            gross[e] = 0.0
        gross[e + 1:e2 + 1] = v[1:] / v[:-1] - 1
        # weights at the end of the segment, for the next turnover
        prev_w = dict(zip(ci, rel[-1] * wv / v[-1])) if len(ci) else {}
    return pd.Series(gross, idx), pd.Series(turn, idx)


def net(gross, turn, cost=COST):
    return gross - turn * cost


def stats(r):
    r = r.dropna()
    if len(r) < 40:
        return {"cagr": np.nan, "vol": np.nan, "sharpe": np.nan, "maxdd": np.nan, "days": len(r)}
    eq = (1 + r).cumprod()
    yrs = len(r) / 252
    cagr = eq.iloc[-1] ** (1 / yrs) - 1
    vol = r.std() * np.sqrt(252)
    return {"cagr": float(cagr), "vol": float(vol),
            "sharpe": float(r.mean() / r.std() * np.sqrt(252)) if r.std() > 0 else 0.0,
            "maxdd": float((eq / eq.cummax() - 1).min()), "days": int(len(r))}
