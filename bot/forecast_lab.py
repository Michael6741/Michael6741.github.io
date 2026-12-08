"""Forecast lab (Dec 2026): what actually predicts BTC and ETH over the next hour, day and week?

Two questions, both scored the way a prediction market scores you (Brier score and log loss, lower is better):

A. Direction: "will the price be higher in 1 hour / 4 hours / 1 day / 1 week?"
   Every signal we have (recent moves, trend, volatility, futures funding, Fear & Greed, hour of day, day of
   week) is tried alone and then combined in a small logistic model that is re-fit every month on past data
   only. The yardstick is "the usual share of up moves" (the base rate). Beating a coin flip is easy to fake;
   beating the base rate out of sample is the real test.

B. Strike ladders: "will the price be above $X at <time>?", the way Kalshi lists Bitcoin and Ether markets
   (a ladder of strikes around today's price that settles at a set hour). This is mostly a volatility
   question: how far can the price move in the time left? Several ways of turning recent prices into a
   probability are compared against the naive yardstick the play-money market uses today (a bell curve
   sized by the last 60 daily moves).

Rules that keep it honest:
- Every forecast at time t uses only data up to t. Settings (vol speed, tail shape, blend weights) are fit on
  the training years only, then frozen for the test years.
- Overlapping windows (a 1-week forecast made every 4 hours) make results look surer than they are, so the
  confidence ranges come from a block bootstrap over whole weeks.
- Anything that looks too good is treated as a bug until proven otherwise.

Data: data/extra/{BTC,ETH}_1h.csv (hourly, Yahoo/Coinbase), data/extra/{coin}_4h.csv (Coinbase since 2017),
funding rates and Fear & Greed from data/extra/.

Run:  python bot/forecast_lab.py   -> results/forecast_lab.json and results/forecast_params.json
(the second file holds the frozen settings that bot/forecaster.py uses live).
"""
import json
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
EXTRA = ROOT / "data" / "extra"
COINS = ("BTC", "ETH")
TEST_START = pd.Timestamp("2023-01-01")      # 4-hour bars: train 2017-2022, test 2023 onward
K_GRID = np.array([-2, -1.5, -1, -0.6, -0.3, 0, 0.3, 0.6, 1, 1.5, 2.0])   # strikes, in typical moves from spot
RNG = np.random.default_rng(7)


# ------------------------------------------------------------------ data
def load_bars(coin, freq):
    """Hourly ('1h') or 4-hour ('4h') closes, regular grid, short gaps filled."""
    df = pd.read_csv(EXTRA / f"{coin}_{freq}.csv", parse_dates=["time"], index_col="time")
    df = df[~df.index.duplicated(keep="last")].sort_index()
    return df["close"].asfreq(freq).ffill(limit=3)


def daily_extra(coin):
    """Funding rate (avg 8h rate per day) and Fear & Greed, shifted one day so only yesterday's value is used."""
    out = {}
    parts = []
    for src in ("deribit", "binance", "kraken"):
        p = EXTRA / f"funding_{src}_{coin}.csv"
        if p.exists():
            parts.append(pd.read_csv(p, parse_dates=["date"], index_col="date")["funding_8h"])
    if parts:
        f = parts[0]
        for s in parts[1:]:
            f = f.combine_first(s)
        out["funding"] = f.sort_index()
    p = EXTRA / "fear_greed.csv"
    if p.exists():
        out["fng"] = pd.read_csv(p, parse_dates=["date"], index_col="date")["fng"].sort_index()
    return out


def to_bars(daily, index):
    """Map a daily series onto bars, using the PREVIOUS day's value (published by then)."""
    d = daily.copy()
    d.index = d.index.normalize() + pd.Timedelta(days=1)
    return d.reindex(index, method="ffill")


# ------------------------------------------------------------------ scoring helpers
def brier(p, y):
    return float(np.mean((p - y) ** 2))


def logloss(p, y):
    p = np.clip(p, 1e-4, 1 - 1e-4)
    return float(-np.mean(y * np.log(p) + (1 - y) * np.log(1 - p)))


def block_ci(diff, times, block="7D", n=400):
    """95% range of the mean of `diff` (model loss minus yardstick loss) by resampling whole weeks."""
    g = pd.Series(diff, index=times).groupby(pd.Grouper(freq=block))
    sums = g.sum().values
    cnts = g.count().values
    keep = cnts > 0
    sums, cnts = sums[keep], cnts[keep]
    if len(sums) < 10:
        return None
    idx = RNG.integers(0, len(sums), size=(n, len(sums)))
    means = sums[idx].sum(1) / cnts[idx].sum(1)
    return [float(np.percentile(means, 2.5)), float(np.percentile(means, 97.5))]


def calib_table(p, y, bins=(0, .05, .15, .3, .45, .55, .7, .85, .95, 1.0001)):
    rows = []
    for lo, hi in zip(bins[:-1], bins[1:]):
        m = (p >= lo) & (p < hi)
        if m.sum() >= 30:
            rows.append(dict(bin=f"{lo:.0%}-{min(hi, 1):.0%}", n=int(m.sum()), said=round(float(p[m].mean()), 3),
                             happened=round(float(y[m].mean()), 3)))
    return rows


# ------------------------------------------------------------------ part A: direction
def features(close, bar_h):
    """Signals known at each bar's close. bar_h = hours per bar."""
    lr = np.log(close).diff()
    per_day = int(24 / bar_h)
    f = pd.DataFrame(index=close.index)
    if bar_h == 1:
        f["Last hour's move"] = lr
        f["Last 4 hours' move"] = np.log(close / close.shift(4))
    else:
        f["Last 4 hours' move"] = lr
    f["Last day's move"] = np.log(close / close.shift(per_day))
    f["Last week's move"] = np.log(close / close.shift(7 * per_day))
    f["Last month's move"] = np.log(close / close.shift(30 * per_day))
    f["Distance from 50-day average"] = np.log(close / close.rolling(50 * per_day, min_periods=40 * per_day).mean())
    f["Volatility: last week vs last 3 months"] = np.log(lr.rolling(7 * per_day, min_periods=5 * per_day).std() / lr.rolling(90 * per_day, min_periods=60 * per_day).std())
    return f


def logistic_fit(X, y, l2=1.0, iters=25):
    """Plain L2-regularised logistic regression by Newton's method (no scikit-learn needed)."""
    X1 = np.column_stack([np.ones(len(X)), X])
    w = np.zeros(X1.shape[1])
    lam = np.full(X1.shape[1], l2); lam[0] = 0
    for _ in range(iters):
        z = np.clip(X1 @ w, -30, 30)
        p = 1 / (1 + np.exp(-z))
        g = X1.T @ (p - y) + lam * w
        H = (X1 * (p * (1 - p))[:, None]).T @ X1 + np.diag(lam)
        step = np.linalg.solve(H, g)
        w -= step
        if np.abs(step).max() < 1e-7:
            break
    return w


def logistic_pred(w, X):
    z = np.clip(np.column_stack([np.ones(len(X)), X]) @ w, -30, 30)
    return 1 / (1 + np.exp(-z))


def direction_study(coin, freq, horizon_bars, label, test_start, extra):
    close = load_bars(coin, freq)
    bar_h = 1 if freq == "1h" else 4
    f = features(close, bar_h)
    if "funding" in extra:
        f["Futures funding rate (yesterday)"] = to_bars(extra["funding"], f.index)
    if "fng" in extra:
        f["Fear & Greed (yesterday)"] = to_bars(extra["fng"], f.index)
    fwd = np.log(close.shift(-horizon_bars) / close)
    hour = pd.Series(f.index.hour, index=f.index)
    dow = pd.Series(f.index.dayofweek, index=f.index)
    df = f.assign(_fwd=fwd, _hour=hour, _dow=dow).dropna(subset=["_fwd"])
    # sample: every bar for short horizons; for long horizons one forecast per 4 hours is plenty
    step = max(1, horizon_bars // 6) if horizon_bars > 6 else 1
    df = df.iloc[::step]
    df["_y"] = (df["_fwd"] > 0).astype(float)
    train, test = df[df.index < test_start], df[df.index >= test_start]
    # the purge: the last training forecasts overlap the first test window, so drop them
    train = train[train.index < test_start - pd.Timedelta(hours=horizon_bars * bar_h)]
    res = dict(coin=coin, horizon=label, bars=freq, train=[str(train.index[0])[:10], str(train.index[-1])[:10]],
               test=[str(test.index[0])[:10], str(test.index[-1])[:10]], n_test=int(len(test)),
               up_share_train=round(float(train["_y"].mean()), 4), up_share_test=round(float(test["_y"].mean()), 4))
    y = test["_y"].values
    base_p = np.full(len(test), train["_y"].mean())
    res["base_rate_brier"] = round(brier(base_p, y), 5)
    res["coin_flip_brier"] = 0.25

    # single signals: up if the signal is above its training median, in the direction that worked in training
    singles = []
    cols = [c for c in f.columns if not c.startswith("_")]
    for c in cols:
        tr, te = train[[c, "_y"]].dropna(), test[[c, "_y"]].dropna()
        if len(tr) < 500 or len(te) < 200:
            continue
        med = tr[c].median()
        hi_tr = tr["_y"][tr[c] > med].mean()
        lo_tr = tr["_y"][tr[c] <= med].mean()
        sign = 1 if hi_tr >= lo_tr else -1
        pick = (te[c] > med) if sign > 0 else (te[c] <= med)
        hit = float(np.where(pick, te["_y"], 1 - te["_y"]).mean())
        # probability version: the training up-share in each half, scored on test
        p = np.where(te[c] > med, hi_tr, lo_tr)
        bs = brier(p, te["_y"].values)
        bs_base = brier(np.full(len(te), tr["_y"].mean()), te["_y"].values)
        ci = block_ci((p - te["_y"].values) ** 2 - (tr["_y"].mean() - te["_y"].values) ** 2, te.index)
        singles.append(dict(signal=c, rule=("higher" if sign > 0 else "lower") + " than usual -> up",
                            train_gap=round(float(abs(hi_tr - lo_tr)), 4), test_hit=round(hit, 4),
                            n=int(len(te)), brier_gain=round(bs_base - bs, 6),
                            ci=None if ci is None else [round(-ci[1], 6), round(-ci[0], 6)]))
    res["signals"] = sorted(singles, key=lambda r: -r["brier_gain"])

    # hour-of-day and day-of-week up-shares (train vs test), to show whether any pattern persists
    if bar_h == 1:
        by = pd.DataFrame({"train": train.groupby("_hour")["_y"].mean(), "test": test.groupby("_hour")["_y"].mean()})
        res["by_hour"] = {int(h): [round(float(a), 3), round(float(b), 3)] for h, (a, b) in by.iterrows()}
        res["hour_pattern_corr"] = round(float(by["train"].corr(by["test"])), 3)
    byd = pd.DataFrame({"train": train.groupby("_dow")["_y"].mean(), "test": test.groupby("_dow")["_y"].mean()})
    res["by_weekday"] = {int(h): [round(float(a), 3), round(float(b), 3)] for h, (a, b) in byd.iterrows()}

    # combined: logistic model, re-fit at the start of every month on everything before it (walk-forward)
    use = [c for c in cols if train[c].notna().mean() > 0.6]
    preds = pd.Series(np.nan, index=test.index)
    for m_start, chunk in test.groupby(pd.Grouper(freq="MS")):
        if chunk.empty:
            continue
        cut = m_start - pd.Timedelta(hours=horizon_bars * bar_h)
        hist = df[df.index < cut].dropna(subset=use)
        mu, sd = hist[use].mean(), hist[use].std().replace(0, 1)
        w = logistic_fit(((hist[use] - mu) / sd).values, hist["_y"].values, l2=50.0)
        Xc = ((chunk[use] - mu) / sd).fillna(0).values
        preds.loc[chunk.index] = logistic_pred(w, Xc)
    p = preds.values
    months = test.index.to_period("M").to_timestamp()
    rate = {m: df[df.index < m - pd.Timedelta(hours=horizon_bars * bar_h)]["_y"].mean() for m in months.unique()}
    yb = np.array([rate[m] for m in months])   # the base rate known at each month's start
    res["combined"] = dict(signals=use, brier=round(brier(p, y), 5), brier_base=round(brier(yb, y), 5),
                           logloss=round(logloss(p, y), 5), logloss_base=round(logloss(yb, y), 5),
                           hit=round(float(((p > 0.5) == (y > 0.5)).mean()), 4),
                           ci_brier_gain=(lambda c: None if c is None else [round(-c[1], 6), round(-c[0], 6)])(
                               block_ci((p - y) ** 2 - (yb - y) ** 2, test.index)),
                           spread=[round(float(np.percentile(p, 5)), 3), round(float(np.percentile(p, 95)), 3)])
    return res


# ------------------------------------------------------------------ part B: "above $X" probability ladders
def ewma_var(lr, lam):
    return (lr ** 2).ewm(alpha=1 - lam, adjust=False).mean()


def ladder_study(coin, freq, horizon_bars, label, test_start, origin_every=1):
    close = load_bars(coin, freq)
    bar_h = 1 if freq == "1h" else 4
    per_day = int(24 / bar_h)
    lr = np.log(close).diff()
    fwd = np.log(close.shift(-horizon_bars) / close)
    daily = close.resample("D").last()
    dlr = np.log(daily).diff()
    # yardstick: the play-money market's rule. 60 daily moves, bell curve, no drift (yesterday's daily data).
    d60 = dlr.rolling(60, min_periods=45).std().shift(1)
    sig_base = to_bars(d60, close.index) * np.sqrt(horizon_bars * bar_h / 24)
    # candidate vol estimates (per bar), all using data up to the bar's close
    cand = {f"EWMA vol, {hl}-day half-life": ewma_var(lr, 0.5 ** (1 / (hl * per_day))) for hl in (0.5, 1, 2, 4, 8, 16)}
    roll = lambda n: (lr ** 2).rolling(n, min_periods=int(n * 0.7)).mean()   # tolerate small data gaps
    rv_d, rv_w, rv_m = roll(per_day), roll(7 * per_day), roll(30 * per_day)
    # recent moves, in units of today's volatility: used to test a short-term "drift" (reversal) tilt
    sd_bar = np.sqrt(roll(7 * per_day))
    x_last = lr / sd_bar
    x_h = np.log(close / close.shift(horizon_bars)) / (sd_bar * np.sqrt(horizon_bars))
    hour = close.index.hour
    # options-implied volatility (Deribit DVOL, % a year), as known when each bar closes -> variance per bar
    dv = pd.Series(np.nan, index=close.index)
    p_dv = EXTRA / f"dvol_{coin}_1h.csv"
    if p_dv.exists():
        d = pd.read_csv(p_dv, parse_dates=["time"], index_col="time")["dvol"].sort_index()
        d.index = d.index + pd.Timedelta(hours=1)                      # an hourly DVOL candle is known at its end
        known = d.reindex(close.index + pd.Timedelta(hours=bar_h), method="ffill", tolerance=pd.Timedelta(hours=3))
        dv = pd.Series(((known.values / 100) ** 2) / (365 * per_day), index=close.index)
    df = pd.DataFrame({"fwd": fwd, "base": sig_base, "rv_d": rv_d, "rv_w": rv_w, "rv_m": rv_m, "hour": hour,
                       "x_last": x_last, "x_h": x_h, "dv": dv,
                       **{k: v for k, v in cand.items()}}, index=close.index).dropna(subset=["fwd", "base", "rv_d", "rv_w", "rv_m", "x_last", "x_h"] + list(cand))
    df = df.iloc[::origin_every]
    cut = test_start - pd.Timedelta(hours=horizon_bars * bar_h)
    tr, te = df[df.index < cut], df[df.index >= test_start]
    # hour-of-day volatility pattern (only matters for short horizons). It drifts over the years (the US-open
    # bump grew after 2023), so it is re-measured at the start of each month from the trailing 365 days.
    hfac = hour_pattern = hf_row = None
    if bar_h == 1 and horizon_bars <= 4:
        sq = lr ** 2
        parts = []
        for m_start, rows in df.groupby(pd.Grouper(freq="MS")):
            if rows.empty:
                continue
            w = sq[(sq.index < m_start) & (sq.index >= m_start - pd.Timedelta(days=365))]
            if len(w) < 24 * 200:
                continue
            a = w.groupby(w.index.hour).mean().reindex(range(24))
            # variance over the next h hours relative to an average h hours, for a forecast made after hour-bar h
            hv = np.array([[a[(h + j + 1) % 24] for j in range(horizon_bars)] for h in range(24)]).sum(1)
            f = pd.Series(hv / (a.mean() * horizon_bars), index=range(24))
            parts.append(pd.Series(f.reindex(rows["hour"].values).values, index=rows.index))
        hf_row = pd.concat(parts).reindex(df.index)
        df = df[hf_row.notna()]
        hf_row = hf_row[hf_row.notna()]
        tr, te = df[df.index < cut], df[df.index >= test_start]
        last = sq[sq.index >= sq.index[-1] - pd.Timedelta(days=365)]
        a = last.groupby(last.index.hour).mean()
        hour_pattern = (a / a.mean()).reindex(range(24)).tolist()      # latest year, for the notes
        hfac = pd.Series([hour_pattern[(h + 1) % 24] for h in range(24)])
    # pick the best EWMA speed and a HAR blend on training data (by how well they size the next move)
    target_var = tr["fwd"] ** 2 / horizon_bars
    scores = {k: float(np.mean(np.log(tr[k]) + target_var / tr[k])) for k in cand}   # Gaussian QLIKE loss
    best_ewma = min(scores, key=scores.get)
    A = np.column_stack([tr["rv_d"], tr["rv_w"], tr["rv_m"]])
    har_w, *_ = np.linalg.lstsq(A, target_var.values, rcond=None)
    har_w = np.clip(har_w, 0, None)
    har_w = har_w / har_w.sum() if har_w.sum() > 0 else np.array([0, 0, 1.0])

    def sig_of(frame, kind):
        if kind == "base":
            return frame["base"].values
        if kind in ("har", "har_nohour"):
            v = frame["rv_d"] * har_w[0] + frame["rv_w"] * har_w[1] + frame["rv_m"] * har_w[2]
        else:
            v = frame[kind]
        s = np.sqrt(v.values * horizon_bars)
        if hf_row is not None and kind not in ("base", "har_nohour"):
            s = s * np.sqrt(hf_row.reindex(frame.index).values)
        return s

    # one fixed ladder of strikes per horizon, spaced in "typical moves" (training std of the h-bar return)
    unit = float(tr["fwd"].std())
    gaps = K_GRID * unit
    y_te = (te["fwd"].values[:, None] > gaps[None, :]).astype(float)
    models = {}

    def score(name, P, note):
        p, y = P.ravel(), y_te.ravel()
        models[name] = dict(note=note, brier=round(brier(p, y), 5), logloss=round(logloss(p, y), 5),
                            by_strike=[round(brier(P[:, j], y_te[:, j]), 5) for j in range(len(gaps))],
                            calibration=calib_table(p, y))
        models[name]["_P"] = P

    from math import erf, sqrt
    phi = np.vectorize(lambda z: 0.5 * (1 + erf(z / sqrt(2))))
    tails = {}
    for kind, nm in (("base", "Yardstick: bell curve, 60 daily moves"), (best_ewma, f"Bell curve, {best_ewma}"),
                     ("har", "Bell curve, HAR blend (day/week/month)")):
        s = sig_of(te, kind)
        score(nm, phi(-(gaps[None, :]) / s[:, None]), "normal distribution, no drift")
        # fat tails: use the training set's own standardised moves (filtered historical simulation)
        z_tr = np.sort((tr["fwd"] / sig_of(tr, kind)).values)
        tails[kind] = z_tr
        P = 1 - np.searchsorted(z_tr, gaps[None, :] / s[:, None], side="right") / len(z_tr)
        score("Real-tail curve, 60 daily moves" if kind == "base" else nm.replace("Bell curve", "Real-tail curve"), np.clip(P, 0.002, 0.998),
              "training moves rescaled by today's volatility (fat tails, skew, scale fixed automatically)")
    if hf_row is not None:   # how much of the gain is the hour-of-day pattern?
        s = sig_of(te, "har_nohour")
        z_tr = np.sort((tr["fwd"] / sig_of(tr, "har_nohour")).values)
        P = 1 - np.searchsorted(z_tr, gaps[None, :] / s[:, None], side="right") / len(z_tr)
        score("Real-tail curve, HAR blend, ignoring hour of day", np.clip(P, 0.002, 0.998),
              "same as the HAR real-tail curve but without the hour-of-day volatility pattern")
    # implied volatility: same test window, only where DVOL exists; HAR + DVOL blend fit on training rows with DVOL
    dv_res = None
    trd, ted = tr.dropna(subset=["dv"]), te.dropna(subset=["dv"])
    if len(trd) > 2000 and len(ted) > 0.9 * len(te):
        A = np.column_stack([trd["rv_d"], trd["rv_w"], trd["rv_m"], trd["dv"]])
        tv = (trd["fwd"] ** 2 / horizon_bars).values
        wd, *_ = np.linalg.lstsq(A, tv, rcond=None)
        wd = np.clip(wd, 0, None)
        hf = (lambda f: np.sqrt(hf_row.reindex(f.index).values)) if hf_row is not None else (lambda f: 1.0)
        sd_tr = np.sqrt(np.column_stack([trd["rv_d"], trd["rv_w"], trd["rv_m"], trd["dv"]]) @ wd * horizon_bars) * hf(trd)
        z = np.sort((trd["fwd"] / sd_tr).values)
        sd_te = np.sqrt(np.column_stack([ted["rv_d"], ted["rv_w"], ted["rv_m"], ted["dv"]]) @ wd * horizon_bars) * hf(ted)
        keep = te.index.isin(ted.index)
        Pd = 1 - np.searchsorted(z, gaps[None, :] / sd_te[:, None], side="right") / len(z)
        # score on the rows that have DVOL, against the yardstick and price-only HAR on the same rows
        yk = y_te[keep]
        def bs(P):
            return brier(P.ravel(), yk.ravel())
        sp = sig_of(ted, "har")
        z_h = tails["har"]
        Ph = 1 - np.searchsorted(z_h, gaps[None, :] / sp[:, None], side="right") / len(z_h)
        Pb = phi(-(gaps[None, :]) / ted["base"].values[:, None])
        z_d = np.sort((trd["fwd"] / np.sqrt(trd["dv"] * horizon_bars)).values)
        Po = 1 - np.searchsorted(z_d, gaps[None, :] / np.sqrt(ted["dv"].values * horizon_bars)[:, None], side="right") / len(z_d)
        dv_res = dict(rows=int(keep.sum()), train_from=str(trd.index[0])[:10], weights=[round(float(x), 3) for x in wd],
                      yardstick=round(bs(Pb), 5), price_only_har=round(bs(np.clip(Ph, .002, .998)), 5),
                      dvol_only=round(bs(np.clip(Po, .002, .998)), 5), har_plus_dvol=round(bs(np.clip(Pd, .002, .998)), 5),
                      ci_gain_vs_har=(lambda c: None if c is None else [round(-c[1], 6), round(-c[0], 6)])(
                          block_ci(((np.clip(Pd, .002, .998) - yk) ** 2 - (np.clip(Ph, .002, .998) - yk) ** 2).mean(1), ted.index)))
    # drift tilt: does the last move (bar, and same length as the horizon) shift the centre? fit on training only
    s_tr, s_te = sig_of(tr, "har"), sig_of(te, "har")
    Xtr = np.column_stack([np.ones(len(tr)), tr["x_last"], tr["x_h"]])
    beta, *_ = np.linalg.lstsq(Xtr, (tr["fwd"] / s_tr).values, rcond=None)
    beta[0] = 0.0                                         # no long-run up-drift assumption, only the tilt
    resid = np.sort((tr["fwd"] / s_tr).values - Xtr @ beta)
    mu_te = np.column_stack([np.zeros(len(te)), te["x_last"], te["x_h"]]) @ beta
    P = 1 - np.searchsorted(resid, gaps[None, :] / s_te[:, None] - mu_te[:, None], side="right") / len(resid)
    score("Real-tail curve, HAR blend + reversal tilt", np.clip(P, 0.002, 0.998),
          "as the HAR real-tail curve, centre nudged by the last bar's move and the last horizon's move")
    drift_beta = [round(float(b), 4) for b in beta[1:]]
    # climatology: ignore today's volatility entirely
    z_all = np.sort(tr["fwd"].values)
    score("No volatility model (all past moves)",
          np.clip(1 - np.searchsorted(z_all, gaps[None, :], side="right") / len(z_all), 0.002, 0.998).repeat(len(te), 0),
          "the same chance every time, from all past moves")
    base_name = "Yardstick: bell curve, 60 daily moves"
    bP = models[base_name]["_P"]
    for name, m in models.items():
        P = m.pop("_P")
        m["brier_skill_vs_yardstick"] = round(1 - m["brier"] / models[base_name]["brier"], 4)
        if name != base_name:
            d = ((P - y_te) ** 2 - (bP - y_te) ** 2).mean(1)
            ci = block_ci(d, te.index)
            m["ci_brier_gain"] = None if ci is None else [round(-ci[1], 6), round(-ci[0], 6)]
        m["_P"] = P
    best = min((k for k in models), key=lambda k: models[k]["logloss"])
    # how much a perfectly patient trader would make against a market that prices like the yardstick,
    # paying Kalshi's fee (0.07 x p x (1-p) per $1 contract) plus a 1-cent spread. An upper bound only.
    P = models[best]["_P"]
    fee = 0.07 * bP * (1 - bP) + 0.01
    buy_yes = P > bP + fee
    buy_no = P < bP - fee
    pnl = np.where(buy_yes, y_te - bP - fee, 0) + np.where(buy_no, (1 - y_te) - (1 - bP) - fee, 0)
    n_tr = int(buy_yes.sum() + buy_no.sum())
    for m in models.values():
        m.pop("_P")
    hours = horizon_bars * bar_h
    return dict(coin=coin, horizon=label, bars=freq, hours=hours, n_test_origins=int(len(te)),
                test=[str(te.index[0])[:10], str(te.index[-1])[:10]], strike_unit_pct=round(unit * 100, 3),
                strikes_pct=[round(float(np.expm1(g)) * 100, 2) for g in gaps],
                implied_vol=dv_res, best_ewma=best_ewma, har_weights=[round(float(x), 3) for x in har_w], drift_beta=drift_beta,
                hour_factor=None if hfac is None else [round(float(x), 3) for x in hfac.values],
                models=models, best=best,
                vs_naive_market=dict(trades=n_tr, avg_profit_per_contract=round(float(pnl.sum() / max(n_tr, 1)), 4),
                                     note="if the market priced like the yardstick; real Kalshi prices are sharper"),
                tail_quantiles={k: [round(float(np.percentile(v, q)), 3) for q in (1, 5, 25, 50, 75, 95, 99)]
                                for k, v in tails.items()},
                _params=dict(har_weights=har_w.tolist(), hour_factor=None if hfac is None else hfac.tolist(),
                             drift_beta=beta[1:].tolist(), best=best, hour_pattern=hour_pattern,
                             z_tail=np.percentile(tails["har"], np.linspace(0.5, 99.5, 199)).tolist(),
                             z_base=np.percentile(tails["base"], np.linspace(0.5, 99.5, 199)).tolist(),
                             z_resid=np.percentile(resid, np.linspace(0.5, 99.5, 199)).tolist()))


# ------------------------------------------------------------------ run everything
def main():
    out = {"direction": [], "ladders": [], "notes": {}}
    params = {}
    for coin in COINS:
        extra = daily_extra(coin)
        h1 = load_bars(coin, "1h")
        # hourly data may be short (Yahoo keeps 2 years): then test on the last 12 months, train on the rest
        # (with Coinbase history since 2017, use the same split as the 4-hour bars: train 2017-2022, test 2023 on)
        h_test = TEST_START if h1.index[0] < TEST_START - pd.Timedelta(days=3 * 365) else \
            max(h1.index[0] + pd.Timedelta(days=330), h1.index[-1] - pd.Timedelta(days=365)).normalize()
        out["notes"][f"{coin}_hourly"] = [str(h1.index[0])[:10], str(h1.index[-1])[:10], str(h_test)[:10]]
        out["direction"].append(direction_study(coin, "1h", 1, "1 hour", h_test, extra))
        out["direction"].append(direction_study(coin, "4h", 1, "4 hours", TEST_START, extra))
        out["direction"].append(direction_study(coin, "4h", 6, "1 day", TEST_START, extra))
        out["direction"].append(direction_study(coin, "4h", 42, "1 week", TEST_START, extra))
        for freq, hb, label, start, every in (("1h", 1, "1 hour", h_test, 1), ("1h", 24, "1 day (hourly data)", h_test, 1),
                                               ("4h", 6, "1 day", TEST_START, 1), ("4h", 42, "1 week", TEST_START, 6)):
            r = ladder_study(coin, freq, hb, label, start, every)
            params.setdefault(coin, {})[f"{r['hours']}h_{freq}"] = r.pop("_params")
            out["ladders"].append(r)
            print(f"{coin} {label:22s} best={r['best']:45s} " +
                  " ".join(f"{k[:28]}={v['brier']:.4f}" for k, v in r["models"].items()))
        for r in out["direction"][-4:]:
            c = r["combined"]
            print(f"{coin} direction {r['horizon']:8s} base {c['brier_base']:.5f} model {c['brier']:.5f} "
                  f"hit {c['hit']:.3f} ci {c['ci_brier_gain']} top signal {r['signals'][0]['signal']} {r['signals'][0]['brier_gain']}")
    (ROOT / "results").mkdir(exist_ok=True)
    (ROOT / "results" / "forecast_lab.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    (ROOT / "results" / "forecast_params.json").write_text(json.dumps(params), encoding="utf-8")


if __name__ == "__main__":
    main()
