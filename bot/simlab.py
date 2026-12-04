"""Simulation lab: thousands of strategies run through thousands of made-up market histories.

Why: real history is one path. A rule tuned on it can look brilliant by luck (see the vault's
"Overfitting" note). Here every rule is run through many *possible* histories instead, and only rules
that hold up across most of them are trusted. Then the survivors are checked once on real years that
neither the rules nor the simulators ever saw.

Two kinds of simulated worlds per market:
  1. "Reshuffled history"  (block bootstrap): real days cut into chunks of a few months and glued back
     together in random order, so the ups, downs and jobs data inside each chunk stay real but the
     sequence is new. Built ONLY from the design years (stocks 1948-1989, crypto 2012-2018).
  2. "Made-up economies"   (regime switching): a little economy that moves between booms, overheating,
     scares, recessions, crashes, recoveries and stagflation (stocks), or accumulation, bull runs,
     blow-off tops, crashes and sideways years (crypto), with unemployment and interest rates moving
     along. Each path also gets a "flavor" (normal, crash-heavy, inflation-heavy, calm, lost decade...)
     so a rule has to work in economies unlike the ones we lived through.

Stocks: one market index + T-bills + unemployment rate (as published, about a month late).
Crypto: Bitcoin plus a simulated Ether that follows Bitcoin with its own swings; cash earns nothing.

The bar for "robust" (judged only in simulations):
  - beats buy-and-hold on return per unit of risk (Sharpe) in at least 55% of paths in BOTH worlds,
  - with a smaller median worst drop in both worlds, and
  - its worst flavor still doesn't lose to buy-and-hold on median Sharpe.
Survivors are then checked on real out-of-sample years (stocks 1990-2026, crypto 2019-2026) with
normal costs, triple costs and trading one day late.

    python bot/simlab.py         -> results/simlab.json, results/simlab_variants.csv  (~10-20 min)
    python bot/simlab.py --quick -> fewer paths, for testing
    python bot/simlab.py --agents -> only results/simlab_agents.json (the new paper agents' records)
"""
import json, sys, time
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
RES = ROOT / "data" / "extra" / "research"
OUT = ROOT / "results"
QUICK = "--quick" in sys.argv
SEED = 2026
P = 60 if QUICK else 400                 # paths per world
N_RANDOM = 200 if QUICK else 2000        # randomly generated rules per market
STOCK_YEARS, CRYPTO_YEARS = 30, 12
WARM_S, WARM_C = 400, 300                # warm-up days so long averages exist before scoring
STOCK_COST, CRYPTO_COST = 0.001, 0.0015
BORROW, LEV_FEE = 0.01, 0.009
UNE_LAG = 28                             # trading days from the start of a month until its jobs number is out


# ======================================================================= vector helpers (paths x days)
def rmean(x, n):
    c = np.cumsum(np.nan_to_num(x), axis=1)
    out = np.full_like(x, np.nan, dtype=float)
    out[:, n - 1] = c[:, n - 1] / n
    out[:, n:] = (c[:, n:] - c[:, :-n]) / n
    return out


def rstd(x, n):
    m = rmean(x, n)
    m2 = rmean(x * x, n)
    return np.sqrt(np.clip(m2 - m * m, 0, None) * n / max(n - 1, 1))


def rmax(x, n):
    return pd.DataFrame(x.T).rolling(n, min_periods=1).max().values.T


def lagged(x, k):
    out = np.full_like(x, np.nan, dtype=float)
    out[:, k:] = x[:, :-k]
    return out


def latch(enter, exit_, start=1.0):
    """1 after an enter signal, 0 after an exit signal, unchanged otherwise (stateful switch)."""
    mark = np.where(enter, 1.0, np.where(exit_, 0.0, np.nan))
    mark[:, 0] = np.where(np.isnan(mark[:, 0]), start, mark[:, 0])
    idx = np.where(~np.isnan(mark), np.arange(mark.shape[1])[None, :], 0)
    idx = np.maximum.accumulate(idx, axis=1)
    return np.take_along_axis(mark, idx, axis=1)


def ewm_vol(r, span, per_year):
    a = 2 / (span + 1)
    out = np.empty_like(r)
    v = np.full(r.shape[0], np.nanvar(r[:, :span], axis=1))
    for t in range(r.shape[1]):
        v = (1 - a) * v + a * r[:, t] ** 2
        out[:, t] = v
    return np.sqrt(out * per_year)


class World:
    """One set of simulated (or real) paths and a cache of the indicators rules ask for."""

    def __init__(self, name, r, rf, une=None, eth=None, per_year=252, warm=WARM_S, flavor=None, cost=STOCK_COST):
        self.name, self.r, self.rf, self.une, self.eth = name, r, rf, une, eth
        self.per_year, self.warm, self.cost = per_year, warm, cost
        self.flavor = flavor if flavor is not None else np.array(["real"] * r.shape[0])
        self.px = np.cumprod(1 + r, axis=1)
        self._c = {}

    def c(self, key, fn):
        if key not in self._c:
            self._c[key] = fn()
        return self._c[key]

    def sma(self, n): return self.c(("sma", n), lambda: rmean(self.px, n))
    def above(self, n): return self.c(("ab", n), lambda: self.px > self.sma(n))
    def rv(self, n): return self.c(("rv", n), lambda: rstd(self.r, n) * np.sqrt(self.per_year))
    def ewv(self, span=30): return self.c(("ewv", span), lambda: ewm_vol(self.r, span, self.per_year))
    def mom(self, n): return self.c(("mom", n), lambda: self.px / lagged(self.px, n) - 1)
    def dd(self, n=252): return self.c(("dd", n), lambda: self.px / rmax(self.px, n) - 1)

    def jobs_weak(self, months):
        n = int(months * 21)
        return self.c(("jw", months), lambda: self.une > rmean(self.une, n) + 1e-9)

    def sahm(self, th):
        def f():
            m3 = rmean(self.une, 63)
            lo = -rmax(-m3, 252)
            return m3 - lo >= th
        return self.c(("sahm", th), f)

    def rates_falling(self, n):
        return self.c(("rfall", n), lambda: self.rf <= lagged(self.rf, n))


# ======================================================================= scoring
def returns(w, W, cost_mult=1.0, delay=1, w_eth=None):
    """Daily strategy returns. w = exposure decided at each close (can be >1 = leverage), held from
    `delay` days later. With w_eth, w is the Bitcoin weight and w_eth the Ether weight."""
    w = np.nan_to_num(w)
    held = np.zeros_like(w)
    held[:, delay:] = w[:, :-delay]
    turn = np.abs(np.diff(held, axis=1, prepend=0.0))
    gross = held * W.r
    tot = held.copy()
    if w_eth is not None:
        we = np.zeros_like(w)
        we[:, delay:] = np.nan_to_num(w_eth)[:, :-delay]
        gross = gross + we * W.eth
        turn = turn + np.abs(np.diff(we, axis=1, prepend=0.0)) * (1 + 0.05 / 0.15)
        tot = tot + we
    lev = np.clip(tot - 1, 0, None)
    drag = (lev * BORROW + (lev > 0) * LEV_FEE) / W.per_year
    return gross + (1 - tot) * W.rf - turn * W.cost * cost_mult - drag


def metrics(p, W):
    p = p[:, W.warm:]
    rf = W.rf[:, W.warm:]
    yrs = p.shape[1] / W.per_year
    lg = np.log1p(np.clip(p, -0.99, None))
    cagr = np.exp(lg.sum(axis=1) / yrs) - 1
    ex = p - rf
    sd = ex.std(axis=1)
    sharpe = np.where(sd > 0, ex.mean(axis=1) / np.where(sd > 0, sd, 1) * np.sqrt(W.per_year), 0)
    eq = np.exp(np.cumsum(lg, axis=1))
    mdd = (eq / np.maximum.accumulate(eq, axis=1) - 1).min(axis=1)
    return {"cagr": cagr, "sharpe": sharpe, "mdd": mdd}


def summarize(m, bench, flavor, ref=None):
    """Compare a rule with buy-and-hold path by path (and with the current best rule, `ref`)."""
    win_s = m["sharpe"] > bench["sharpe"]
    win_r = m["cagr"] > bench["cagr"]
    out = {"cagr": float(np.median(m["cagr"])), "cagr_p10": float(np.percentile(m["cagr"], 10)),
           "sharpe": float(np.median(m["sharpe"])), "mdd": float(np.median(m["mdd"])),
           "mdd_p10": float(np.percentile(m["mdd"], 10)),
           "win_sharpe": float(win_s.mean()), "win_return": float(win_r.mean()),
           "ex_sharpe": float(np.median(m["sharpe"] - bench["sharpe"])),
           "ex_cagr": float(np.median(m["cagr"] - bench["cagr"])),
           "ruin": float((m["mdd"] < -0.6).mean())}
    fl = {}
    for f in np.unique(flavor):
        k = flavor == f
        fl[str(f)] = {"ex_sharpe": float(np.median(m["sharpe"][k] - bench["sharpe"][k])),
                      "ex_cagr": float(np.median(m["cagr"][k] - bench["cagr"][k])),
                      "win_sharpe": float(win_s[k].mean())}
    out["flavors"] = fl
    out["worst_flavor_ex_sharpe"] = min(v["ex_sharpe"] for v in fl.values())
    if ref is not None:
        out["vs_ref_win_sharpe"] = float((m["sharpe"] > ref["sharpe"]).mean())
        out["vs_ref_ex_sharpe"] = float(np.median(m["sharpe"] - ref["sharpe"]))
        out["vs_ref_ex_cagr"] = float(np.median(m["cagr"] - ref["cagr"]))
        out["vs_ref_ex_mdd"] = float(np.median(m["mdd"] - ref["mdd"]))
    return out


# ======================================================================= stock worlds
def stock_data():
    f = pd.read_csv(RES / "french_ff3_daily.csv", parse_dates=["date"], index_col="date")
    mkt = (f["Mkt-RF"] + f["RF"]).rename("r")
    rf = f["RF"].rename("rf")
    une_m = pd.read_csv(RES / "fred.csv", parse_dates=["date"], index_col="date")["UNRATE"].dropna()
    return mkt, rf, une_m


def real_stock_world(start="1948-01-01"):
    """The real market as one 'path', with the jobs number as it was known each day."""
    mkt, rf, une_m = stock_data()
    mkt, rf = mkt[start:], rf[start:]
    d = mkt.index
    une = une_m.copy()
    une.index = une.index + pd.Timedelta(days=40)
    une = une.reindex(d.union(une.index)).ffill().reindex(d).bfill()
    W = World("real", mkt.values[None, :], rf.values[None, :], une.values[None, :])
    W.dates = d
    return W


def bootstrap_stock(rng, P, years, mean_block=12):
    """Reshuffled history: blocks of whole months (daily returns, T-bill rate and that month's change in
    unemployment) drawn from 1948-1989 and joined into new 30-year histories."""
    mkt, rf, une_m = stock_data()
    mkt, rf = mkt["1948-01-01":"1989-12-31"], rf["1948-01-01":"1989-12-31"]
    months = mkt.index.to_period("M")
    groups = [(mkt[months == m].values, rf[months == m].values) for m in months.unique()]
    du = une_m["1948-01-01":"1989-12-31"].diff().fillna(0).values
    M = len(groups)
    n_month = years * 12 + WARM_S // 21 + 2
    T = n_month * 21
    R = np.zeros((P, T)); RF = np.zeros((P, T)); U = np.zeros((P, T))
    for p in range(P):
        seq = []
        i = rng.integers(M)
        while len(seq) < n_month:
            seq.append(i)
            i = rng.integers(M) if rng.random() < 1 / mean_block else (i + 1) % M
        r, f, u = [], [], []
        lvl = rng.uniform(3.5, 6.5)
        for m in seq:
            rr, ff = groups[m]
            lvl = float(np.clip(lvl + du[m], 2.5, 15))
            r.append(rr); f.append(ff); u.append(np.full(len(rr), lvl))
        r, f, u = np.concatenate(r)[:T], np.concatenate(f)[:T], np.concatenate(u)[:T]
        R[p, :len(r)], RF[p, :len(f)], U[p, :len(u)] = r, f, u
    Ul = np.empty_like(U); Ul[:, UNE_LAG:] = U[:, :-UNE_LAG]; Ul[:, :UNE_LAG] = U[:, :1]
    return World("Reshuffled history", R, RF, Ul, flavor=np.array(["reshuffled"] * P))


# regime: yearly drift, yearly vol, unemployment change per month, T-bill target, mean length (days)
S_REG = {
    "expansion":   (0.15, 0.13, -0.03, 0.045, 1000),
    "overheating": (0.07, 0.16, -0.01, 0.065, 350),
    "scare":       (-0.40, 0.25, 0.00, 0.040, 40),
    "recession":   (-0.18, 0.26, 0.25, 0.015, 220),
    "crash":       (-1.60, 0.60, 0.50, 0.005, 25),
    "recovery":    (0.32, 0.19, -0.12, 0.010, 300),
    "stagflation": (0.00, 0.20, 0.05, 0.090, 400),
}
S_NEXT = {
    "expansion":   {"overheating": .30, "scare": .38, "recession": .14, "crash": .08, "stagflation": .10},
    "overheating": {"expansion": .25, "recession": .40, "scare": .15, "stagflation": .20},
    "scare":       {"expansion": .70, "recession": .20, "crash": .10},
    "recession":   {"recovery": .65, "crash": .25, "stagflation": .10},
    "crash":       {"recovery": .60, "recession": .40},
    "recovery":    {"expansion": .85, "scare": .15},
    "stagflation": {"recession": .50, "recovery": .30, "expansion": .20},
}
S_FLAVORS = {   # how each kind of economy bends the base model
    "normal": {},
    "crash-heavy": {"crash": 2.5, "scare": 2.0},
    "inflation-heavy": {"stagflation": 3.0, "overheating": 2.0},
    "calm": {"recession": 0.4, "crash": 0.3, "scare": 0.6},
    "lost decade": {"_drift": -0.05},
    "fast crashes, late jobs data": {"crash": 2.5, "_une_lag": 2.0},
}


def regime_paths(rng, P, T, reg, nxt, flavors, per_year):
    """Shared engine: each path walks between regimes; returns regime index per day and the flavor."""
    names = list(reg)
    fl_names = list(flavors)
    flavor = np.array([fl_names[i % len(fl_names)] for i in range(P)])
    state = np.zeros((P, T), dtype=int)
    for p in range(P):
        mult = flavors[flavor[p]]
        s = 0 if "expansion" not in names else names.index("expansion")
        s = rng.integers(len(names)) if "expansion" not in names else s
        t = 0
        while t < T:
            dur = max(5, int(rng.exponential(reg[names[s]][4])))
            state[p, t:t + dur] = s
            t += dur
            opts = nxt[names[s]]
            pr = np.array([opts[k] * mult.get(k, 1.0) for k in opts])
            s = names.index(list(opts)[rng.choice(len(opts), p=pr / pr.sum())])
    return names, state, flavor


def regime_stock(rng, P, years):
    T = years * 252 + WARM_S
    names, st, flavor = regime_paths(rng, P, T, S_REG, S_NEXT, S_FLAVORS, 252)
    par = np.array([S_REG[n][:4] for n in names])
    mu, vol, du, rft = (par[st, i] for i in range(4))
    drift_shift = np.array([S_FLAVORS[f].get("_drift", 0.0) for f in flavor])[:, None]
    mu = mu * rng.uniform(0.75, 1.25, (P, 1)) + drift_shift
    z = rng.standard_t(4, (P, T)) / np.sqrt(2)                      # fat tails, unit variance
    R = mu / 252 + vol / np.sqrt(252) * z
    RF = np.zeros((P, T)); rf = np.full(P, 0.04)
    U = np.zeros((P, T)); u = rng.uniform(3.5, 6.5, P)
    for t in range(T):
        rf = rf + (rft[:, t] - rf) / 120 + rng.normal(0, 0.0006, P)
        rf = np.clip(rf, 0, 0.16)
        RF[:, t] = rf / 252
        u = np.clip(u + du[:, t] / 21 + 0.015 * (5.5 - u) / 21 + rng.normal(0, 0.1 / np.sqrt(21), P), 2.5, 16)
        U[:, t] = u
    # jobs numbers are published monthly, about a month late (twice as late in the "late data" flavor)
    month_start = (np.arange(T) // 21) * 21
    Um = U[:, month_start]
    lag = np.where(np.array([S_FLAVORS[f].get("_une_lag", 1.0) for f in flavor]) > 1, 2 * UNE_LAG, UNE_LAG)
    Ul = np.empty_like(Um)
    for p in range(P):
        k = lag[p]
        Ul[p, k:] = Um[p, :-k]; Ul[p, :k] = Um[p, 0]
    W = World("Made-up economies", R, RF, Ul, flavor=flavor)
    W.regime = st
    W.regime_names = names
    return W


# ======================================================================= crypto worlds
def crypto_data():
    b = pd.read_csv(ROOT / "data" / "history" / "BTC.csv", parse_dates=["date"], index_col="date")["close"]
    e = pd.read_csv(ROOT / "data" / "history" / "ETH.csv", parse_dates=["date"], index_col="date")["close"]
    return b, e


def fake_eth(rng, btc_r):
    """Ether as Bitcoin with more kick (beta 1.2) plus its own wandering relative trend and noise."""
    P, T = btc_r.shape
    rel = np.zeros((P, T)); x = np.zeros(P)
    for t in range(T):
        x = x * (1 - 1 / 90) + rng.normal(0, 0.0012, P)
        rel[:, t] = x
    return np.clip(1.2 * btc_r + rel + rng.normal(0, 0.45 / np.sqrt(365), (P, T)), -0.9, 3)


def bootstrap_crypto(rng, P, years, mean_block=60):
    b, _ = crypto_data()
    r = b["2012-01-01":"2018-12-31"].pct_change().dropna().clip(-0.6, 1.5)
    # keep the real ups and downs but tone the growth down to about 40% a year: 2012-2018 grew ~200% a
    # year, which no one should plan on again (it would make simply holding look unbeatable)
    lg = np.log1p(r.values)
    r = np.expm1(lg - lg.mean() + np.log(1.4) / 365)
    T = years * 365 + WARM_C
    R = np.zeros((P, T))
    for p in range(P):
        i = rng.integers(len(r)); out = []
        while len(out) < T:
            out.append(r[i])
            i = rng.integers(len(r)) if rng.random() < 1 / mean_block else (i + 1) % len(r)
        R[p] = out
    return World("Reshuffled history", R, np.zeros_like(R), eth=fake_eth(rng, R), per_year=365, warm=WARM_C,
                 flavor=np.array(["reshuffled"] * P), cost=CRYPTO_COST)


C_REG = {
    "accumulation": (0.45, 0.55, 0, 0, 260),
    "bull":         (1.80, 0.70, 0, 0, 330),
    "blow-off":     (5.00, 1.00, 0, 0, 45),
    "crash":        (-1.20, 0.80, 0, 0, 200),
    "sideways":     (0.10, 0.50, 0, 0, 220),
}
C_NEXT = {
    "accumulation": {"bull": .75, "sideways": .25},
    "bull":         {"blow-off": .45, "crash": .30, "sideways": .25},
    "blow-off":     {"crash": 1.0},
    "crash":        {"accumulation": .6, "sideways": .4},
    "sideways":     {"bull": .45, "crash": .30, "accumulation": .25},
}
C_FLAVORS = {
    "normal": {},
    "fading bubbles": {"_fade": True},
    "choppy": {"sideways": 3.0, "_short": True},
    "giant bubbles": {"blow-off": 2.0, "_boost": 1.3},
    "long winter": {"crash": 2.0, "_drift": -0.25},
}


def regime_crypto(rng, P, years):
    T = years * 365 + WARM_C
    names, st, flavor = regime_paths(rng, P, T, C_REG, C_NEXT, C_FLAVORS, 365)
    par = np.array([C_REG[n][:2] for n in names])
    mu, vol = par[st, 0].copy(), par[st, 1]
    mu = mu * rng.uniform(0.7, 1.3, (P, 1))
    for p, f in enumerate(flavor):
        cfg = C_FLAVORS[f]
        if cfg.get("_fade"):                         # each later boom is weaker than the last
            up = mu[p] > 0.5
            mu[p] = np.where(up, mu[p] * np.linspace(1.3, 0.35, T), mu[p])
        if cfg.get("_boost"):
            mu[p] = np.where(mu[p] > 0, mu[p] * cfg["_boost"], mu[p])
        mu[p] += cfg.get("_drift", 0.0)
    z = rng.standard_t(3, (P, T)) / np.sqrt(3)
    R = mu / 365 + vol / np.sqrt(365) * z
    jumps = rng.random((P, T)) < 0.0004          # one-day flash crashes
    R = np.where(jumps, -rng.uniform(0.15, 0.4, (P, T)), R)
    R = np.clip(R, -0.6, 1.0)
    W = World("Made-up economies", R, np.zeros_like(R), eth=fake_eth(rng, R), per_year=365, warm=WARM_C,
              flavor=flavor, cost=CRYPTO_COST)
    W.regime, W.regime_names = st, names
    return W


def real_crypto_world():
    b, e = crypto_data()
    df = pd.concat([b, e], axis=1, keys=["BTC", "ETH"])["2015-08-08":].dropna()
    r = df.pct_change().fillna(0)
    W = World("real", r["BTC"].values[None, :], np.zeros((1, len(r))), eth=r["ETH"].values[None, :],
              per_year=365, warm=0, cost=CRYPTO_COST)
    W.dates = r.index
    return W


# ======================================================================= stock rules
def stock_rules():
    """name -> (family, settings, builder(World) -> exposure array). 'New' families are invented here."""
    R = {}

    def add(fam, name, params, fn):
        R[name] = (fam, params, fn)

    for L in (1.0, 1.25, 1.5, 2.0):
        add("Buy and hold", f"Hold {L}x", {"lev": L}, lambda W, L=L: np.full(W.r.shape, L))
    for n in (50, 100, 150, 200, 250, 300):
        for b in (0.0, 0.02, 0.05):
            for L in (1.0, 1.5):
                add("Trend switch", f"Trend n={n} band={b} lev={L}", {"n": n, "band": b, "lev": L},
                    lambda W, n=n, b=b, L=L: L * latch(W.px > W.sma(n) * (1 + b), W.px < W.sma(n) * (1 - b)))
    for f, s in ((10, 50), (20, 100), (50, 150), (50, 200), (100, 200), (20, 200), (100, 300)):
        for L in (1.0, 1.5):
            add("Crossover", f"Cross {f}/{s} lev={L}", {"fast": f, "slow": s, "lev": L},
                lambda W, f=f, s=s, L=L: L * (W.sma(f) > W.sma(s)))
    for n in (63, 126, 189, 252):
        for L in (1.0, 1.5):
            add("Momentum", f"Momentum {n}d lev={L}", {"n": n, "lev": L}, lambda W, n=n, L=L: L * (W.mom(n) > 0))
    for tv in (0.10, 0.12, 0.15, 0.18, 0.20):
        for n in (21, 63):
            for cap in (1.0, 1.5, 2.0):
                add("Volatility target", f"Vol target {tv} n={n} cap={cap}", {"tv": tv, "n": n, "cap": cap},
                    lambda W, tv=tv, n=n, cap=cap: np.clip(tv / np.maximum(W.rv(n), 1e-6), 0, cap))
    for ma in (100, 150, 200, 250, 300):
        for u in (6, 9, 12, 18):
            for L in (1.0, 1.25, 1.5, 2.0):
                add("Jobs + trend", f"Jobs+trend ma={ma} u={u}m lev={L}", {"ma": ma, "u": u, "lev": L},
                    lambda W, ma=ma, u=u, L=L: L * (W.above(ma) | ~W.jobs_weak(u)))
    for th in (0.3, 0.5, 0.7):
        for L in (1.0, 1.5):
            add("Jobs only", f"Sahm-style th={th} lev={L}", {"th": th, "lev": L},
                lambda W, th=th, L=L: L * ~W.sahm(th))
    for d in (0.1, 0.2, 0.3):
        for L in (1.5, 2.0):
            add("Buy the dip", f"Dip lever d={d} lev={L}", {"dd": d, "lev": L},
                lambda W, d=d, L=L: np.where(W.dd() < -d, L, 1.0))

    # ---------- new rules invented for this study ----------
    # Crash brake: Jobs + trend, plus a fast exit when the market drops hard in a few weeks with
    # volatility exploding (the 2020 kind of crash jobs data is too slow for); back in above the 50-day avg.
    for x in (0.08, 0.10, 0.15):
        for v in (0.30, 0.40):
            for ma in (200, 250):
                for L in (1.0, 1.5):
                    def brake(W, x=x, v=v, ma=ma, L=L):
                        base = W.above(ma) | ~W.jobs_weak(12)
                        panic = (W.mom(20) < -x) & (W.rv(20) > v)
                        safe = latch(W.above(50), panic, 1.0)
                        return L * (base & (safe > 0))
                    add("New: Jobs + trend + crash brake", f"Crash brake x={x} v={v} ma={ma} lev={L}",
                        {"drop": x, "vol": v, "ma": ma, "lev": L}, brake)
    # Calm leverage: lean in (Lhi) only when the market is rising AND calm; hold 1x otherwise; go to
    # T-bills only when price trend AND jobs both look bad.
    for Lhi in (1.5, 2.0):
        for v in (0.12, 0.15, 0.20):
            for ma in (150, 200, 250):
                def calm_lev(W, Lhi=Lhi, v=v, ma=ma):
                    on = W.above(ma) | ~W.jobs_weak(12)
                    hot = W.above(ma) & (W.rv(63) < v)
                    return np.where(on, np.where(hot, Lhi, 1.0), 0.0)
                add("New: Calm leverage", f"Calm lev Lhi={Lhi} v={v} ma={ma}", {"lev_hi": Lhi, "vol": v, "ma": ma}, calm_lev)
    # Jobs-gated volatility target: size by volatility (calm = more), but only step fully out when the
    # price trend AND jobs both turn bad.
    for tv in (0.12, 0.15, 0.18):
        for cap in (1.5, 2.0):
            for ma in (200, 250):
                def gated(W, tv=tv, cap=cap, ma=ma):
                    on = W.above(ma) | ~W.jobs_weak(12)
                    return on * np.clip(tv / W.rv(63), 0, cap)
                add("New: Jobs-gated vol target", f"Gated vol tv={tv} cap={cap} ma={ma}", {"tv": tv, "cap": cap, "ma": ma}, gated)
    # Two of three alarms: step out only when at least two of: price below average, jobs worsening,
    # volatility above a threshold.
    for ma in (150, 200, 250):
        for u in (6, 12):
            for v in (0.2, 0.25, 0.3):
                for L in (1.0, 1.5):
                    def two3(W, ma=ma, u=u, v=v, L=L):
                        alarms = (~W.above(ma)).astype(int) + W.jobs_weak(u).astype(int) + (W.rv(21) > v).astype(int)
                        return L * (alarms < 2)
                    add("New: Two of three alarms", f"2-of-3 ma={ma} u={u} v={v} lev={L}",
                        {"ma": ma, "u": u, "vol": v, "lev": L}, two3)
    return R


def stock_primitives():
    P = []
    for n in (20, 50, 100, 150, 200, 250, 300): P.append((f"price above {n}d avg", lambda W, n=n: W.above(n)))
    for f, s in ((10, 50), (20, 100), (50, 200)): P.append((f"{f}d avg above {s}d avg", lambda W, f=f, s=s: W.sma(f) > W.sma(s)))
    for n in (21, 63, 126, 252): P.append((f"up over {n}d", lambda W, n=n: W.mom(n) > 0))
    for n in (21, 63):
        for v in (0.10, 0.15, 0.20, 0.25): P.append((f"{n}d vol below {v:.0%}", lambda W, n=n, v=v: W.rv(n) < v))
    for d in (0.1, 0.2, 0.3): P.append((f"less than {d:.0%} below 1y high", lambda W, d=d: W.dd() > -d))
    for u in (6, 12, 18): P.append((f"jobs not worsening ({u}m)", lambda W, u=u: ~W.jobs_weak(u)))
    for n in (63, 126, 252): P.append((f"T-bill rate not rising ({n}d)", lambda W, n=n: W.rates_falling(n)))
    return P


# ======================================================================= crypto rules
def twin(W, n=50, tv=0.4, tilt=True, both=True):
    """Twin Trend in the simulator (no 10% trade band): BTC and ETH each held above their n-day average,
    sized to tv yearly volatility, split 50/50 and tilted 75/25 toward the stronger one."""
    pe = np.cumprod(1 + W.eth, axis=1)
    def ev():
        return ewm_vol(W.eth, 30, 365)
    eth_vol = W.c(("eth_ewv",), ev)
    wb = W.above(n) * np.clip(tv / W.ewv(30), 0, 1) / (2 if both else 1)
    if not both:
        return wb, None
    we = (pe > W.c(("eth_sma", n), lambda: rmean(pe, n))) * np.clip(tv / eth_vol, 0, 1) / 2
    if tilt:
        ratio = pe / W.px
        t = W.c(("tilt",), lambda: (ratio > rmean(ratio, 50)).astype(float))
        tot = wb + we
        wb2, we2 = wb * (1.5 - t), we * (0.5 + t)
        s = wb2 + we2
        k = np.where(s > 0, tot / np.where(s > 0, s, 1), 0)
        wb, we = wb2 * k, we2 * k
    return wb, we


def crypto_rules():
    R = {}

    def add(fam, name, params, fn):
        R[name] = (fam, params, fn)

    add("Buy and hold", "Hold BTC", {}, lambda W: np.ones(W.r.shape))
    for n in (10, 20, 30, 40, 50, 75, 100, 150, 200, 250):
        add("Moving-average filter", f"MA filter {n}", {"n": n}, lambda W, n=n: W.above(n).astype(float))
    for f, s in ((5, 20), (10, 30), (10, 50), (20, 50), (20, 100), (30, 100), (50, 100), (50, 200), (100, 200)):
        add("Crossover", f"Cross {f}/{s}", {"fast": f, "slow": s}, lambda W, f=f, s=s: (W.sma(f) > W.sma(s)).astype(float))
    for n in (7, 14, 21, 30, 45, 60, 90, 120, 180, 270, 365):
        add("Momentum", f"Momentum {n}d", {"n": n}, lambda W, n=n: (W.mom(n) > 0).astype(float))
    for a in (20, 30, 50, 100):
        for b in (10, 20, 50):
            if b < a:
                add("Donchian breakout", f"Donchian {a}/{b}", {"entry": a, "exit": b},
                    lambda W, a=a, b=b: latch(W.px >= rmax(W.px, a), W.px <= -rmax(-W.px, b), 0.0))
    for tv in (0.2, 0.3, 0.4, 0.6, 0.8):
        add("Volatility target", f"Vol target {tv}", {"tv": tv}, lambda W, tv=tv: np.clip(tv / W.ewv(30), 0, 1))
    for n in (20, 30, 50, 75, 100, 150):
        for tv in (0.3, 0.4, 0.6, 1.0):
            for tilt in (True, False):
                add("Twin Trend family", f"Twin n={n} tv={tv} tilt={tilt}", {"n": n, "tv": tv, "tilt": tilt},
                    lambda W, n=n, tv=tv, tilt=tilt: twin(W, n, tv, tilt))
            add("Trend + vol target (BTC only)", f"BTC trend n={n} tv={tv}", {"n": n, "tv": tv},
                lambda W, n=n, tv=tv: twin(W, n, tv, both=False)[0])

    # ---------- new rules invented for this study ----------
    # Trend ladder: hold a share of BTC equal to the share of its 20/50/100/200-day averages it is above,
    # sized by volatility; needs at least k of 4 to hold anything.
    for k in (1, 2, 3):
        for tv in (0.4, 0.6, 1.0):
            def ladder(W, k=k, tv=tv):
                c = sum(W.above(n).astype(float) for n in (20, 50, 100, 200))
                return np.where(c >= k, c / 4, 0) * np.clip(tv / W.ewv(30), 0, 1)
            add("New: Trend ladder", f"Ladder k={k} tv={tv}", {"min_votes": k, "tv": tv}, ladder)
    # Bubble brake: trend-following, but take half off when the price is stretched far above its
    # 200-day average (blow-off tops end in crashes).
    for n in (30, 50, 100):
        for s in (2.0, 2.5, 3.0):
            def bubble(W, n=n, s=s):
                return W.above(n) * np.where(W.px > s * W.sma(200), 0.5, 1.0)
            add("New: Bubble brake", f"Bubble brake n={n} stretch={s}", {"n": n, "stretch": s}, bubble)
            def twin_bubble(W, n=n, s=s):
                wb, we = twin(W, n, 0.4, True)
                k = np.where(W.px > s * W.sma(200), 0.5, 1.0)
                return wb * k, we * k
            add("New: Twin Trend + bubble brake", f"Twin+bubble n={n} stretch={s}", {"n": n, "stretch": s}, twin_bubble)
    # Crash cool-off: after a 25-40% fall from the 1-year high, sit out until the price is back above its
    # 100-day average (stops trend rules buying every dead-cat bounce in a long winter).
    for d in (0.25, 0.4):
        for n in (30, 50):
            def cool(W, d=d, n=n):
                ok = latch(W.above(100), W.dd(365) < -d, 1.0)
                return (W.above(n) & (ok > 0)).astype(float)
            add("New: Crash cool-off", f"Cool-off dd={d} n={n}", {"dd": d, "n": n}, cool)
    # Slow-and-fast agreement: hold BTC when either the 200-day trend is up and the 20-day is up, or
    # momentum over 90 days is strongly positive (>30%); vol-sized.
    for tv in (0.4, 0.6):
        def agree(W, tv=tv):
            on = (W.above(200) & W.above(20)) | (W.mom(90) > 0.3)
            return on * np.clip(tv / W.ewv(30), 0, 1)
        add("New: Slow-and-fast agreement", f"Agreement tv={tv}", {"tv": tv}, agree)
    return R


def crypto_primitives():
    P = []
    for n in (10, 20, 30, 50, 100, 150, 200): P.append((f"price above {n}d avg", lambda W, n=n: W.above(n)))
    for f, s in ((10, 50), (20, 100), (50, 200)): P.append((f"{f}d avg above {s}d avg", lambda W, f=f, s=s: W.sma(f) > W.sma(s)))
    for n in (7, 14, 30, 60, 90, 180): P.append((f"up over {n}d", lambda W, n=n: W.mom(n) > 0))
    for v in (0.4, 0.6, 0.8): P.append((f"30d vol below {v:.0%}", lambda W, v=v: W.rv(30) < v))
    for d in (0.3, 0.5): P.append((f"less than {d:.0%} below 1y high", lambda W, d=d: W.dd(365) > -d))
    for s in (2.0, 3.0): P.append((f"not {s}x above 200d avg", lambda W, s=s: W.px < s * W.sma(200)))
    return P


def random_rules(rng, prims, n, levs, offs, vt=None):
    """Randomly built rules: 1-3 conditions joined by AND / OR / 'majority', exposure when on/off."""
    R = {}
    tries = 0
    while len(R) < n and tries < n * 20:
        tries += 1
        k = int(rng.integers(1, 4))
        idx = sorted(rng.choice(len(prims), k, replace=False).tolist())
        op = "and" if k == 1 else str(rng.choice(["and", "or", "majority"]))
        on = float(rng.choice(levs)); off = float(rng.choice(offs))
        size = str(rng.choice(["fixed", "vol"])) if vt else "fixed"
        name = f"[{op}] " + " | ".join(prims[i][0] for i in idx) + f" -> on {on} off {off} {size}"
        if name in R:
            continue
        def fn(W, idx=idx, op=op, on=on, off=off, size=size):
            cs = [prims[i][1](W) for i in idx]
            if op == "and": c = np.logical_and.reduce(cs)
            elif op == "or": c = np.logical_or.reduce(cs)
            else: c = sum(x.astype(int) for x in cs) * 2 > len(cs)
            w = np.where(c, on, off)
            if size == "vol":
                w = w * np.clip(vt / W.ewv(30), 0, 1)
            return w
        R[name] = ("Random rule", {"conditions": [prims[i][0] for i in idx], "join": op, "on": on, "off": off, "size": size}, fn)
    return R


# ======================================================================= runner
def run_rule(fn, W, mult=1.0, delay=1):
    w = fn(W)
    return returns(w[0], W, mult, delay, w_eth=w[1]) if isinstance(w, tuple) else returns(w, W, mult, delay)


def evaluate(rules, worlds, bench_name, ref_name, log_every=250):
    """Run every rule in every world, compared path by path with buy-and-hold and with `ref_name`."""
    rows = {}
    bench, ref = {}, {}
    for W in worlds:
        bench[W.name] = metrics(run_rule(rules[bench_name][2], W), W)
        ref[W.name] = metrics(run_rule(rules[ref_name][2], W), W)
    t0 = time.time()
    for i, (name, (fam, params, fn)) in enumerate(rules.items()):
        rows[name] = {"family": fam, "params": params, "worlds": {}}
        for W in worlds:
            rows[name]["worlds"][W.name] = summarize(metrics(run_rule(fn, W), W), bench[W.name], W.flavor, ref[W.name])
        if i % log_every == 0:
            print(f"  {i}/{len(rules)} rules  ({time.time() - t0:.0f}s)", flush=True)
    return rows


def robust(row, worlds, min_win=0.55):
    """The simulation bar (see top of file)."""
    ws = [row["worlds"][w] for w in worlds]
    bench_dd = [row["_bench_dd"][w] for w in worlds]
    return (all(x["win_sharpe"] >= min_win for x in ws)
            and all(x["mdd"] > b for x, b in zip(ws, bench_dd))
            and all(x["worst_flavor_ex_sharpe"] >= 0 for x in ws))


def real_check(fn, W, start, bench_fn, end=None, ref_fn=None):
    """Real out-of-sample years: normal costs, triple costs, one day late; vs buy-and-hold."""
    def go(f, mult=1.0, delay=1):
        p = run_rule(f, W, mult, delay)
        k = (W.dates >= pd.Timestamp(start)) & (W.dates <= pd.Timestamp(end or "2100-01-01"))
        sub = World("x", p[:, k], W.rf[:, k], per_year=W.per_year, warm=0)
        m = metrics(sub.r, sub)
        return {k2: float(v[0]) for k2, v in m.items()}
    out = {"normal": go(fn), "triple_costs": go(fn, 3.0), "day_late": go(fn, 1.0, 2), "bench": go(bench_fn)}
    if ref_fn is not None:
        out["ref"] = go(ref_fn)
        out["beats_ref"] = (out["normal"]["sharpe"] > out["ref"]["sharpe"] and out["normal"]["mdd"] >= out["ref"]["mdd"]
                            and min(out["triple_costs"]["sharpe"], out["day_late"]["sharpe"]) > out["ref"]["sharpe"])
    b = out["bench"]
    out["beats_return"] = out["normal"]["cagr"] > b["cagr"]
    out["beats_sharpe"] = out["normal"]["sharpe"] > b["sharpe"]
    out["smaller_drop"] = out["normal"]["mdd"] >= b["mdd"]
    out["survives_stress"] = min(out["triple_costs"]["sharpe"], out["day_late"]["sharpe"]) > b["sharpe"]
    return out


def calib(W, rules, bench):
    m = metrics(returns(rules[bench][2](W), W), W)
    return {"cagr": float(np.median(m["cagr"])), "cagr_p10": float(np.percentile(m["cagr"], 10)),
            "cagr_p90": float(np.percentile(m["cagr"], 90)), "sharpe": float(np.median(m["sharpe"])),
            "mdd": float(np.median(m["mdd"])), "mdd_p10": float(np.percentile(m["mdd"], 10))}


def study(market):
    rng = np.random.default_rng(SEED + (0 if market == "stocks" else 1))
    if market == "stocks":
        worlds = [bootstrap_stock(rng, P, STOCK_YEARS), regime_stock(rng, P, STOCK_YEARS)]
        rules = stock_rules()
        rules.update(random_rules(rng, stock_primitives(), N_RANDOM, (1.0, 1.5, 2.0), (0.0, 0.5)))
        bench, ref = "Hold 1.0x", "Jobs+trend ma=250 u=12m lev=1.0"
        real = real_stock_world()
        design, test = ("1949-06-01", "1989-12-31"), "1990-01-01"
    else:
        worlds = [bootstrap_crypto(rng, P, CRYPTO_YEARS), regime_crypto(rng, P, CRYPTO_YEARS)]
        rules = crypto_rules()
        rules.update(random_rules(rng, crypto_primitives(), N_RANDOM, (1.0,), (0.0, 0.5), vt=0.4))
        bench, ref = "Hold BTC", "Twin n=50 tv=0.4 tilt=True"
        real = real_crypto_world()
        design, test = ("2016-06-01", "2018-12-31"), "2019-01-01"
    print(f"{market}: {len(rules)} rules x {len(worlds)} worlds x {P} paths", flush=True)
    cal = {W.name: calib(W, rules, bench) for W in worlds}
    cal["real design years"] = None
    rows = evaluate(rules, worlds, bench, ref)
    names = [W.name for W in worlds]
    bdd = {W.name: rows[bench]["worlds"][W.name]["mdd"] for W in worlds}
    for r in rows.values():
        r["_bench_dd"] = bdd
    # real design years: what a person tuning on real history alone would have picked
    bfn = rules[bench][2]
    for name, (fam, params, fn) in rules.items():
        rows[name]["real_design"] = real_check(fn, real, design[0], bfn, design[1])["normal"]
    cal["real design years"] = rows[bench]["real_design"]
    for name, r in rows.items():
        r["robust"] = robust(r, names)
        r["score"] = min(r["worlds"][w]["ex_sharpe"] for w in names)   # worst-world edge in Sharpe
    return rules, rows, names, real, test, bench, ref, cal


def pick_survivors(rows, rules, names, real, test, bench, ref, k=14):
    rob = [n for n, r in rows.items() if r["robust"]]
    rob.sort(key=lambda n: -rows[n]["score"])
    seen, picks = {}, []
    for n in rob:                                # best few per family so one family can't crowd out the rest
        f = rows[n]["family"]
        if seen.get(f, 0) < 3:
            picks.append(n); seen[f] = seen.get(f, 0) + 1
        if len(picks) >= k:
            break
    out = {}
    for n in picks:
        out[n] = real_check(rules[n][2], real, test, rules[bench][2], ref_fn=rules[ref][2])
    # also: robust rules that beat the current best rule in most simulated paths of both worlds
    better = [n for n in rob if all(rows[n]["worlds"][w]["vs_ref_win_sharpe"] >= 0.55 and rows[n]["worlds"][w]["vs_ref_ex_mdd"] >= 0
                                    for w in names) and n != ref]
    better.sort(key=lambda n: -min(rows[n]["worlds"][w]["vs_ref_ex_sharpe"] for w in names))
    beat_ref = {n: real_check(rules[n][2], real, test, rules[bench][2], ref_fn=rules[ref][2]) for n in better[:10]}
    return rob, out, beat_ref


def overfit_demo(rows, rules, real, test, bench, names):
    """What happens if you pick the best rule on real design years only (the classic mistake)."""
    rnd = [n for n, r in rows.items() if r["family"] == "Random rule"]
    allr = list(rows)
    def top(pool, key):
        return sorted(pool, key=key, reverse=True)[:10]
    best_real = top(allr, lambda n: rows[n]["real_design"]["sharpe"])
    best_sim = top(allr, lambda n: rows[n]["score"])
    def oos(lst):
        return [{"rule": n, "family": rows[n]["family"], "design_sharpe": rows[n]["real_design"]["sharpe"],
                 "sim_score": rows[n]["score"], "robust": rows[n]["robust"],
                 "test": real_check(rules[n][2], real, test, rules[bench][2])["normal"]} for n in lst]
    d = pd.DataFrame({"design": [rows[n]["real_design"]["sharpe"] for n in rnd],
                      "sim": [rows[n]["score"] for n in rnd]})
    test_sh = [real_check(rules[n][2], real, test, rules[bench][2])["normal"]["sharpe"] for n in rnd]
    d["test"] = test_sh
    return {"picked_on_real_design_years": oos(best_real), "picked_on_simulations": oos(best_sim),
            "random_rules": len(rnd), "random_beat_bench_sim_share": float(np.mean([rows[n]["robust"] for n in rnd])),
            "rank_corr_design_vs_test": float(d["design"].rank().corr(d["test"].rank())),
            "rank_corr_sim_vs_test": float(d["sim"].rank().corr(d["test"].rank()))}


def decades(rules, real, names, market):
    """Real out-of-sample returns by period, so a good total can't hide a bad decade."""
    cuts = ([("1990s", "1990", "1999"), ("2000s", "2000", "2009"), ("2010s", "2010", "2019"), ("2020-26", "2020", "2026")]
            if market == "stocks" else [(str(y), str(y), str(y)) for y in range(2019, 2027)])
    out = {}
    for n in dict.fromkeys(names):
        p = run_rule(rules[n][2], real)[0]
        s = pd.Series(p, real.dates)
        out[n] = {lab: float((1 + s[a:f"{b}-12-31"]).prod() ** (real.per_year / max(len(s[a:f"{b}-12-31"]), 1)) - 1) for lab, a, b in cuts}
    return out


def flat(rows, names):
    recs = []
    for n, r in rows.items():
        rec = {"rule": n, "family": r["family"], "robust": r["robust"], "score": r["score"],
               "params": json.dumps(r["params"])}
        for w in names:
            x = r["worlds"][w]
            pre = "boot" if "Reshuffled" in w else "regime"
            for k in ("cagr", "cagr_p10", "sharpe", "mdd", "win_sharpe", "win_return", "ex_sharpe", "ex_cagr", "ruin",
                      "worst_flavor_ex_sharpe", "vs_ref_win_sharpe", "vs_ref_ex_sharpe", "vs_ref_ex_mdd"):
                rec[f"{pre}_{k}"] = x[k]
        rec.update({f"real_design_{k}": v for k, v in r["real_design"].items()})
        recs.append(rec)
    return pd.DataFrame(recs)


AGENT_RULES = {   # paper agents built from the lab's winners -> the rule they came from
    "Twin Trend, bigger risk budget": ("crypto", "Twin n=50 tv=1.0 tilt=True"),
    "Twin Trend + bubble brake": ("crypto", "Twin+bubble n=100 stretch=3.0"),
    "Jobs + trend + crash brake": ("stocks", "Crash brake x=0.08 v=0.3 ma=250 lev=1.0"),
    "Two of three alarms": ("stocks", "2-of-3 ma=250 u=6 v=0.2 lev=1.0"),
}


def write_agent_summary():
    """results/simlab_agents.json: for each new paper agent, its simulation record and (crypto) its real
    2019-2026 score with the live agent code, judged with the same bar as any change to Twin Trend."""
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import team as T
    lab = json.loads((OUT / "simlab.json").read_text())
    b, e = crypto_data()
    close = pd.concat([b, e], axis=1, keys=["BTC", "ETH"])
    tw = T.score(T.twin(close), close)
    live = {"Twin Trend, bigger risk budget": T.twin_like(close, 50, 1.0), "Twin Trend + bubble brake": T.bubble_brake(close)}
    out = {"_twin": tw}
    for name, (mk, rule) in AGENT_RULES.items():
        row = lab["markets"][mk]["rows"].get(rule, {})
        sims = {w: {k: row["worlds"][w][k] for k in ("cagr", "sharpe", "mdd", "win_sharpe", "vs_ref_win_sharpe", "ruin")}
                for w in row.get("worlds", {})}
        rec = {"market": mk, "rule": rule, "robust": row.get("robust"), "sims": sims}
        if name in live:
            sc = T.score(live[name], close)
            rec.update(score=sc, beats_twin=T.beats(sc, tw))
        out[name] = rec
    (OUT / "simlab_agents.json").write_text(json.dumps(out, indent=1, default=float))
    return out


def main():
    if "--agents" in sys.argv:
        write_agent_summary()
        return
    OUT.mkdir(exist_ok=True)
    result = {"paths": P, "random_rules": N_RANDOM, "stock_years": STOCK_YEARS, "crypto_years": CRYPTO_YEARS,
              "seed": SEED, "markets": {}}
    tables = []
    for market in ("stocks", "crypto"):
        t0 = time.time()
        rules, rows, names, real, test, bench, ref, cal = study(market)
        rob, surv, beat_ref = pick_survivors(rows, rules, names, real, test, bench, ref)
        ov = overfit_demo(rows, rules, real, test, bench, names)
        fams = {}
        for n, r in rows.items():
            f = fams.setdefault(r["family"], {"rules": 0, "robust": 0, "best": None, "best_score": -9})
            f["rules"] += 1; f["robust"] += r["robust"]
            if r["score"] > f["best_score"]:
                f["best_score"], f["best"] = r["score"], n
        for f in fams.values():
            b = rows[f["best"]]
            f["best_worlds"] = {w: {k: b["worlds"][w][k] for k in ("cagr", "sharpe", "mdd", "win_sharpe", "ex_cagr")} for w in names}
        top = sorted(rob, key=lambda n: -rows[n]["score"])[:60]      # every rule is in simlab_variants.csv
        keep = (set(top) | set(surv) | {bench, ref} | {f["best"] for f in fams.values()} | set(beat_ref)
                | {r for m, r in AGENT_RULES.values() if m == market})
        result["markets"][market] = {
            "rules": len(rows), "robust": len(rob), "worlds": names, "calibration": cal, "bench": bench, "ref": ref,
            "test_start": test, "families": fams, "survivors": surv, "beat_ref_in_sims": beat_ref, "overfitting": ov,
            "rows": {n: {k: v for k, v in rows[n].items() if k != "_bench_dd"} for n in keep},
            "ref_test": real_check(rules[ref][2], real, test, rules[bench][2]),
            "by_decade": decades(rules, real, [bench, ref] + list(surv)[:6] + list(beat_ref)[:4], market),
            "seconds": round(time.time() - t0)}
        df = flat(rows, names); df.insert(0, "market", market); tables.append(df)
        print(f"{market}: {len(rob)} robust of {len(rows)} ({time.time() - t0:.0f}s)", flush=True)
    (OUT / "simlab.json").write_text(json.dumps(result, indent=1, default=float))
    pd.concat(tables).round(4).to_csv(OUT / "simlab_variants.csv", index=False)
    write_agent_summary()


if __name__ == "__main__":
    main()
