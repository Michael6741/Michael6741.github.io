"""Candidate strategies. Each returns a weights DataFrame (date x symbol)."""
import numpy as np, pandas as pd


def hodl(close, sym="BTC"):
    w = pd.DataFrame(0.0, index=close.index, columns=close.columns)
    w[sym] = close[sym].notna().astype(float)
    return w


def sma_trend(close, sym="BTC", n=150):
    w = pd.DataFrame(0.0, index=close.index, columns=close.columns)
    w[sym] = (close[sym] > close[sym].rolling(n).mean()).astype(float)
    return w


def multi_trend(close, syms=("BTC", "ETH"), n=150, target_vol=None):
    w = pd.DataFrame(0.0, index=close.index, columns=close.columns)
    for s in syms:
        on = (close[s] > close[s].rolling(n).mean()).astype(float)
        if target_vol:
            rv = close[s].pct_change(fill_method=None).rolling(30).std() * np.sqrt(365)
            on = on * (target_vol / rv).clip(upper=1.0)
        w[s] = on / len(syms)
    return w.fillna(0)


def liquid_universe(close, vol, top=20, min_age=120):
    """Boolean mask: coin is among the `top` by 30-day average USD volume and has min_age days."""
    dv = vol.rolling(30, min_periods=20).mean()
    age = close.notna().cumsum()
    dv = dv.where(age >= min_age)
    rank = dv.rank(axis=1, ascending=False)
    return rank <= top


def breadth(close, vol, top=20, n=50):
    uni = liquid_universe(close, vol, top)
    above = close > close.rolling(n, min_periods=n).mean()
    return (above & uni).sum(axis=1) / uni.sum(axis=1).replace(0, np.nan)


def rebalance_days(index, every=7):
    return pd.Series(np.arange(len(index)) % every == 0, index=index)


def momentum_rotation(close, vol, lookback=28, k=5, top=20, every=7, gate="btc",
                      gate_n=100, breadth_thr=0.5, skip=0, vol_weight=False):
    uni = liquid_universe(close, vol, top)
    mom = close.shift(skip) / close.shift(lookback + skip) - 1
    mom = mom.where(uni)
    rank = mom.rank(axis=1, ascending=False)
    pick = (rank <= k) & (mom > 0)
    if vol_weight:
        iv = 1 / close.pct_change(fill_method=None).rolling(30).std()
        raw = iv.where(pick)
        w = raw.div(raw.sum(axis=1), axis=0).fillna(0) * pick.sum(axis=1).clip(upper=k).div(k).values[:, None]
    else:
        w = pick.astype(float) / k
    if gate == "btc":
        on = close["BTC"] > close["BTC"].rolling(gate_n).mean()
    elif gate == "breadth":
        on = breadth(close, vol, top) > breadth_thr
    elif gate == "both":
        on = (close["BTC"] > close["BTC"].rolling(gate_n).mean()) & (breadth(close, vol, top) > breadth_thr)
    else:
        on = pd.Series(True, index=close.index)
    w = w.mul(on.astype(float), axis=0)
    # only trade on rebalance days, but exit immediately when the gate turns off
    rb = rebalance_days(close.index, every) | (on != on.shift(1))
    w = w.where(rb).ffill().fillna(0)
    return w


def breadth_core(close, vol, top=20, n=50, thr=0.5, core=("BTC", "ETH"), sat_k=0, lookback=28):
    """Hold BTC/ETH (and optionally top-momentum alts) only while market breadth is healthy."""
    b = breadth(close, vol, top, n)
    on = (b > thr).astype(float)
    w = pd.DataFrame(0.0, index=close.index, columns=close.columns)
    for s in core:
        w[s] = on / (len(core) + (1 if sat_k else 0))
    if sat_k:
        sat = momentum_rotation(close, vol, lookback, sat_k, top, gate=None)
        sat = sat.drop(columns=list(core), errors="ignore")
        w = w.add(sat.mul(on, axis=0) / (len(core) + 1), fill_value=0)
    return w.fillna(0)


def trend_score(px, lengths=(20, 50, 100, 150, 200)):
    """Fraction of moving averages the price is above (0..1). Smooths the on/off switch and
    avoids betting everything on one lucky lookback."""
    sc = sum((px > px.rolling(n).mean()).astype(float) for n in lengths) / len(lengths)
    return sc.where(px.rolling(max(lengths)).count() >= max(lengths) * 0.9, 0.0)


def ensemble(close, vol, syms=("BTC", "ETH"), lengths=(20, 50, 100, 150, 200), target_vol=0.5,
             breadth_n=None, breadth_thr=0.4, top=20, every=1, band=0.0, rel_tilt=False):
    w = pd.DataFrame(0.0, index=close.index, columns=close.columns)
    if breadth_n:
        b = breadth(close, vol, top, breadth_n)
        gate = (b > breadth_thr).astype(float).fillna(1.0)
    else:
        gate = 1.0
    # split capital across the coins that have enough history on each day
    live = sum(close[s].rolling(max(lengths)).count().ge(max(lengths)).astype(float) for s in syms).replace(0, np.nan)
    for s in syms:
        px = close[s]
        sc = trend_score(px, lengths)
        if target_vol:
            rv = px.pct_change(fill_method=None).ewm(span=30).std() * np.sqrt(365)
            sc = sc * (target_vol / rv).clip(upper=1.0)
        w[s] = (sc / live).fillna(0)
    if rel_tilt and len(syms) == 2:
        a, b2 = syms
        ratio = close[b2] / close[a]
        tilt = (ratio > ratio.rolling(50).mean()).astype(float)  # 1 -> ETH stronger
        tilt = tilt.where(ratio.rolling(50).count() >= 50, 0.5)   # neutral until enough history
        tot = w[a] + w[b2]
        w[a] = w[a] * (1.5 - tilt); w[b2] = w[b2] * (0.5 + tilt)
        w[[a, b2]] = w[[a, b2]].mul((tot / (w[a] + w[b2]).replace(0, np.nan)).fillna(0), axis=0)
    w = w.mul(gate, axis=0) if breadth_n else w
    w = w.fillna(0)
    # trade only when target moves enough (cuts fee drag)
    if band > 0 or every > 1:
        out = w.copy(); last = w.iloc[0].copy()
        rb = rebalance_days(close.index, every)
        for i, (d, row) in enumerate(w.iterrows()):
            if rb.iloc[i] and (row - last).abs().sum() > band or ((row == 0).all() and (last != 0).any()):
                last = row.copy()
            out.iloc[i] = last.values
        w = out
    return w
