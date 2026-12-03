"""Shared data loading + vectorised daily backtest engine.

Convention: weights decided with data up to the close of day t are held during day t+1
(crypto trades 24/7, so the daily close at 00:00 UTC is the next day's open).
Costs are charged on turnover: fee + slippage per side, higher for altcoins.
"""
from pathlib import Path
import numpy as np, pandas as pd

ROOT = Path(__file__).resolve().parent.parent
MAJORS = {"BTC", "ETH"}
FEE = 0.0010            # 0.10% taker fee (typical spot exchange)
SLIP_MAJOR = 0.0005     # 0.05% slippage BTC/ETH
SLIP_ALT = 0.0015       # 0.15% slippage altcoins
DAYS = 365


def load():
    df = pd.read_parquet(ROOT / "data" / "prices.parquet")
    close = df.pivot_table(index="date", columns="symbol", values="close").sort_index()
    vol = df.pivot_table(index="date", columns="symbol", values="volume").sort_index()
    close = close[close.index < pd.Timestamp.utcnow().tz_localize(None).normalize()]  # drop today's partial bar
    close = close.asfreq("D")
    vol = vol.reindex(close.index)
    # Data hygiene: Yahoo/CMC feeds have occasional one-day spikes. A coin's price is set
    # to NaN on a day where it jumps >5x and fully reverses the next day.
    r = close.pct_change(fill_method=None)
    spike = (r > 4) & (r.shift(-1) < -0.75)
    close = close.mask(spike).ffill(limit=3)
    return close, vol


def cost_vector(cols):
    return pd.Series([FEE + (SLIP_MAJOR if c in MAJORS else SLIP_ALT) for c in cols], index=cols)


def run(weights, close, start=None, end=None):
    """weights: DataFrame (date x symbol) of target weights decided at that day's close.
    Returns daily net return series."""
    w = weights.reindex(close.index).fillna(0.0)
    rets = close.pct_change(fill_method=None).fillna(0.0).clip(-0.95, 10)
    held = w.shift(1).fillna(0.0)
    gross = (held * rets).sum(axis=1)
    # drift-aware turnover: compare target with drifted previous weights
    drift = held * (1 + rets)
    tot = 1 + gross
    drift = drift.div(tot.replace(0, np.nan), axis=0).fillna(0)
    turnover = (w - drift).abs()
    costs = (turnover * cost_vector(w.columns)).sum(axis=1)
    net = gross - costs
    if start: net = net[start:]
    if end: net = net[:end]
    return net


def stats(r):
    r = r.dropna()
    if len(r) < 30:
        return {}
    eq = (1 + r).cumprod()
    yrs = len(r) / DAYS
    cagr = eq.iloc[-1] ** (1 / yrs) - 1
    vol = r.std() * np.sqrt(DAYS)
    dd = (eq / eq.cummax() - 1).min()
    sharpe = r.mean() / r.std() * np.sqrt(DAYS) if r.std() > 0 else 0
    return {"CAGR": cagr, "Vol": vol, "Sharpe": sharpe, "MaxDD": dd,
            "Calmar": cagr / abs(dd) if dd < 0 else np.nan, "Final x": eq.iloc[-1]}
