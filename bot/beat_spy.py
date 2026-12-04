"""Can anything beat the S&P 500?  An honest test of new data and ideas, for stocks and crypto.

Data (downloaded by bot/fetch_research.py into data/extra/research/):
  Ken French factors and long-only portfolios (daily since 1926), FRED macro series, Shiller,
  Yahoo daily prices (ETFs, ^GSPC, BTC), plus the crypto data already in data/history and data/extra.

The bar ("beats the S&P 500"), judged only on years the settings were NOT picked on:
  1. higher yearly return than buying and holding the market, and
  2. higher Sharpe (return per unit of risk), and
  3. a worst drop no deeper than the market's, and
  4. still higher return with triple costs, and trading one day late, and
  5. at least 60% of nearby settings also beat the market on return, and
  6. a luck test: the real timing beats 300 randomly shifted copies of itself (p < 0.10).

Stocks are tested on 1927-1989 (pick settings) and 1990-2026 (test). Crypto ideas have far less
history: picked on data before 2019 and tested on 2019-2026.

    python bot/beat_spy.py            -> results/beat_spy.json, results/beat_spy_curves.csv
"""
import json, sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
RES = ROOT / "data" / "extra" / "research"
OUT = ROOT / "results"
COST = 0.001            # 0.10% per dollar traded (same as the stock agents)
LEV_FEE = 0.009         # yearly expense of a 2x/3x index fund
BORROW = 0.01           # yearly spread over T-bills paid on the borrowed part of a leveraged position
STOCK_SPLIT = ("1989-12-31", "1990-01-01")
CRYPTO_SPLIT = ("2018-12-31", "2019-01-01")
rng = np.random.default_rng(7)


# ---------------------------------------------------------------- data
def french(name):
    p = RES / f"french_{name}.csv"
    return pd.read_csv(p, parse_dates=["date"], index_col="date") if p.exists() else None


def fred():
    p = RES / "fred.csv"
    return pd.read_csv(p, parse_dates=["date"], index_col="date") if p.exists() else pd.DataFrame()


def yahoo():
    p = RES / "yahoo_daily.csv"
    return pd.read_csv(p, parse_dates=["date"], index_col="date") if p.exists() else pd.DataFrame()


def market():
    """Daily US market total return and T-bill rate since 1926 (Ken French / CRSP)."""
    f = french("ff3_daily")
    return (f["Mkt-RF"] + f["RF"]).rename("mkt"), f["RF"].rename("rf")


def released(s, lag_days, idx):
    """A macro series as it was known on each day: value dated d becomes known lag_days later."""
    s = s.dropna().copy()
    s.index = s.index + pd.Timedelta(days=lag_days)
    return s.reindex(idx.union(s.index)).ffill().reindex(idx)


# ---------------------------------------------------------------- engine
def run(w, r, rf, cost=COST, lag=1, fee=True):
    """w: exposure decided at each close (0 = T-bills, 1 = fully in, 2 = twice leveraged).
    Earns w*r + (1-w)*rf from the next day (lag=1) onward, pays costs on changes in exposure and,
    when leveraged, a borrowing spread plus a leveraged-fund fee."""
    w = w.reindex(r.index).ffill().fillna(0).shift(lag).fillna(0)
    turn = w.diff().abs().fillna(w.abs())
    lev = (w - 1).clip(lower=0)
    drag = (lev * BORROW + (lev > 0) * LEV_FEE) / 252 if fee else 0
    return w * r + (1 - w) * rf - turn * cost - drag


def stats(r, rf):
    r = r.dropna()
    rf = rf.reindex(r.index).fillna(0)
    if len(r) < 60:
        return None
    eq = (1 + r).cumprod()
    yrs = len(r) / 252
    ex = r - rf
    return {"cagr": float(eq.iloc[-1] ** (1 / yrs) - 1), "vol": float(r.std() * np.sqrt(252)),
            "sharpe": float(ex.mean() / ex.std() * np.sqrt(252)) if ex.std() > 0 else 0.0,
            "maxdd": float((eq / eq.cummax() - 1).min()), "years": round(yrs, 1),
            "start": str(r.index[0].date()), "end": str(r.index[-1].date())}


def sma_above(px, n):
    return (px > px.rolling(n).mean()).astype(float)


def luck_p(w, r, rf, base, start, n=300):
    """Share of randomly shifted copies of the exposure that earn at least the real one (test period)."""
    real = (1 + run(w, r, rf)[start:]).prod()
    wv = w.reindex(r.index).ffill().fillna(0)
    beats = 0
    for _ in range(n):
        k = int(rng.integers(252, len(wv) - 252))
        sh = pd.Series(np.roll(wv.values, k), wv.index)
        beats += (1 + run(sh, r, rf)[start:]).prod() >= real
    return (beats + 1) / (n + 1)


# ---------------------------------------------------------------- strategies (stocks)
def stock_candidates(mkt, rf, macro):
    """name -> (description, param grid, builder(params) -> (exposure, asset returns))."""
    px = (1 + mkt).cumprod()
    une = released(macro.get("UNRATE", pd.Series(dtype=float)), 40, mkt.index) if "UNRATE" in macro else None
    spread = None
    if {"BAA", "AAA"} <= set(macro):
        spread = released(macro["BAA"] - macro["AAA"], 40, mkt.index)
    mom = french("mom10_daily")
    op = french("op_daily")
    C = {}

    C["Trend switch"] = ("Holds the market while it is above its N-day average, T-bills below.",
                         [{"n": n} for n in (100, 150, 200, 250)],
                         lambda p: (sma_above(px, p["n"]), mkt))

    C["Leveraged buy and hold"] = ("Always holds L times the market (like a 2x index fund), no timing.",
                                   [{"lev": l} for l in (1.25, 1.5, 2.0, 3.0)],
                                   lambda p: (pd.Series(p["lev"], mkt.index), mkt))

    C["Leveraged trend"] = ("Holds L times the market while it is above its N-day average, T-bills below.",
                            [{"lev": l, "n": n} for l in (1.25, 1.5, 2.0, 3.0) for n in (100, 150, 200, 250)],
                            lambda p: (sma_above(px, p["n"]) * p["lev"], mkt))

    if une is not None:
        def growth_trend(p):
            weak = une > une.rolling(p["u"]).mean()
            return ((px > px.rolling(p["n"]).mean()) | ~weak).astype(float) * p["lev"], mkt
        def matched(p):
            # leverage set so the strategy's ups and downs match the market's over the DESIGN years only
            w1, _ = growth_trend(dict(p, lev=1.0))
            r1 = run(w1, mkt, rf, fee=False)[:STOCK_SPLIT[0]]
            lev = float(np.clip(mkt[:STOCK_SPLIT[0]].std() / r1[r1.index >= "1949-01-01"].std(), 1.0, 2.0))
            return w1 * round(lev, 2), mkt
        C["Jobs + trend, risk-matched"] = ("Jobs + trend, scaled up (with a 2x index fund) until its swings match the "
                                           "market's, using only 1949-1989 to set the scale.",
                                           [{"n": n, "u": u} for n in (150, 200, 250) for u in (126, 252, 365)], matched)
        C["Jobs + trend"] = ("Leaves the market only when BOTH its price is below its N-day average AND "
                             "unemployment is rising (above its own average). Optionally leveraged.",
                             [{"n": n, "u": u, "lev": l} for n in (150, 200, 250) for u in (126, 252, 365)
                              for l in (1.0, 1.5, 2.0)], growth_trend)

    if spread is not None:
        def credit(p):
            stress = spread > spread.rolling(p["s"]).mean() * p["k"]
            return ((px > px.rolling(p["n"]).mean()) | ~stress).astype(float) * p["lev"], mkt
        C["Credit stress + trend"] = ("Leaves the market only when its price is below its N-day average AND "
                                      "corporate-bond spreads are widening (fear of defaults).",
                                      [{"n": n, "s": s, "k": k, "lev": l} for n in (150, 200, 250) for s in (126, 252)
                                       for k in (1.0, 1.1) for l in (1.0, 1.5, 2.0)], credit)

    if mom is not None:
        mhi = [c for c in mom.columns if "Hi" in c][0]
        p9 = [c for c in mom.columns if "PRIOR" in c and "9" in c]
        top2 = (mom[mhi] + mom[p9[0]]) / 2 if p9 else mom[mhi]
        # monthly re-sort of a top decile trades roughly 4x its value per year; charge it
        mdrag = {"top 10%": 4.0, "top 20%": 3.0}
        def momentum(p):
            r = (mom[mhi] if p["k"] == "top 10%" else top2).reindex(mkt.index)
            r = r - mdrag[p["k"]] * COST * 2 / 252
            ppx = (1 + r.fillna(0)).cumprod()
            w = sma_above(ppx, p["n"]) if p["n"] else pd.Series(1.0, mkt.index)
            return w * p["lev"], r.fillna(mkt)
        C["Momentum stocks"] = ("Holds the stocks that rose most over the past year (Ken French momentum "
                                "portfolios, value-weighted, after trading costs), optional trend switch and leverage.",
                                [{"k": k, "n": n, "lev": l} for k in mdrag for n in (0, 200) for l in (1.0, 1.5)],
                                momentum)

    if op is not None:
        ohi = [c for c in op.columns if c == "Hi 30"]
        if ohi:
            def quality(p):
                r = op[ohi[0]].reindex(mkt.index) - 0.5 * COST * 2 / 252
                ppx = (1 + r.fillna(0)).cumprod()
                w = sma_above(ppx, p["n"]) if p["n"] else pd.Series(1.0, mkt.index)
                return w * p["lev"], r.fillna(mkt)
            C["Profitable companies"] = ("Holds the 30% most profitable companies (operating profit / book equity, "
                                         "Ken French), optional trend switch and leverage. Data from 1963.",
                                         [{"n": n, "lev": l} for n in (0, 200) for l in (1.0, 1.25, 1.5)], quality)
    return C


# ---------------------------------------------------------------- strategies (crypto)
def crypto_data():
    btc = pd.read_csv(ROOT / "data/history/BTC.csv", parse_dates=["date"], index_col="date")["close"]
    eth = pd.read_csv(ROOT / "data/history/ETH.csv", parse_dates=["date"], index_col="date")["close"]
    y = yahoo()
    spy = y["SPY"].dropna() if "SPY" in y else None
    if spy is None:
        cl = pd.read_parquet(ROOT / "data/stocks/closes_base.parquet", columns=["SPY", "BIL"])
        spy = cl["SPY"].dropna()
    _, rf = market()
    return btc, eth, spy, rf


def crypto_candidates():
    btc, eth, spy, rf = crypto_data()
    # common calendar: stock-market days (crypto trades every day; we only act on stock days)
    idx = spy.index[(spy.index >= "2014-10-01")]
    b = btc.reindex(idx, method="ffill")
    rb, rs = b.pct_change().fillna(0), spy.reindex(idx).pct_change().fillna(0)
    rfd = rf.reindex(idx).ffill().fillna(rf.iloc[-1])
    macro = fred()
    stable = None
    p = RES / "stablecoins.csv"
    if p.exists():
        stable = pd.read_csv(p, parse_dates=["date"], index_col="date")["stablecoin_usd"]
        stable = stable[stable > 0].reindex(idx, method="ffill")
    C = {}

    def mix(btc_w, sleeve_w):
        """Portfolio return: SPY with a BTC sleeve. btc_w = BTC exposure decided daily (0..1) within the sleeve."""
        def f(p):
            sl = p["sleeve"]
            wb = btc_w(p).reindex(idx).ffill().fillna(0).shift(1).fillna(0)
            r = (1 - sl) * rs + sl * (wb * rb + (1 - wb) * rfd)
            # monthly rebalance cost of the sleeve + timing turnover
            r = r - wb.diff().abs().fillna(0) * sl * COST * 2.5
            return r
        return f

    bpx = b
    C["S&P 500 + Bitcoin sleeve"] = (
        "Holds the S&P 500 with a small slice in Bitcoin, rebalanced monthly; no timing.",
        [{"sleeve": s} for s in (0.05, 0.10, 0.15)], mix(lambda p: pd.Series(1.0, idx), None))
    C["S&P 500 + Bitcoin trend sleeve"] = (
        "Holds the S&P 500 with a slice in Bitcoin only while Bitcoin is above its N-day average (T-bills otherwise).",
        [{"sleeve": s, "n": n} for s in (0.05, 0.10, 0.15) for n in (50, 100, 200)],
        mix(lambda p: sma_above(bpx, p["n"]), None))
    if stable is not None:
        def liq(p):
            g = stable.pct_change(p["g"]) > 0
            return (sma_above(bpx, p["n"]).astype(bool) & g.fillna(False)).astype(float)
        C["S&P 500 + Bitcoin liquidity sleeve"] = (
            "Like the trend sleeve, but Bitcoin is held only while stablecoin supply (dollars parked in crypto) is growing.",
            [{"sleeve": s, "n": n, "g": g} for s in (0.05, 0.10, 0.15) for n in (50, 100, 200) for g in (30, 60)],
            mix(liq, None))
    if "WALCL" in macro:
        fed = released(macro["WALCL"], 7, idx)
        def fedliq(p):
            g = fed.pct_change(p["g"]) > 0
            return (sma_above(bpx, p["n"]).astype(bool) & g.fillna(False)).astype(float)
        C["S&P 500 + Bitcoin Fed-liquidity sleeve"] = (
            "Like the trend sleeve, but Bitcoin is held only while the Fed's balance sheet is growing.",
            [{"sleeve": s, "n": n, "g": g} for s in (0.05, 0.10, 0.15) for n in (50, 100, 200) for g in (63, 126)],
            mix(fedliq, None))
    return C, rs, rfd, idx


# ---------------------------------------------------------------- evaluation
def beats(s, b):
    return s and b and s["cagr"] > b["cagr"] and s["sharpe"] > b["sharpe"] and s["maxdd"] >= b["maxdd"] - 1e-9


def evaluate_stocks():
    mkt, rf = market()
    macro = fred()
    split_end, split_start = STOCK_SPLIT
    bench = mkt
    out = {"benchmark": {"design": stats(bench[:split_end], rf), "test": stats(bench[split_start:], rf),
                         "full": stats(bench, rf)}, "candidates": {}}
    curves = {"Market (buy and hold)": (1 + bench[split_start:]).cumprod()}
    for name, (desc, grid, build) in stock_candidates(mkt, rf, macro).items():
        rows = []
        for p in grid:
            w, r = build(p)
            net = run(w, r, rf)
            first = r.dropna().index[0] if r.first_valid_index() is not None else r.index[0]
            first = max(first, w.dropna().index[0] if w.first_valid_index() is not None else first)
            net = net[first:]
            d, t = stats(net[:split_end], rf), stats(net[split_start:], rf)
            if not d or not t:
                continue
            bd = stats(bench[net.index[0]:split_end], rf)
            rows.append({"params": p, "design": d, "test": t, "bench_design": bd, "net": net, "w": w, "r": r})
        if not rows:
            continue
        # pick the setting with the best design-period Sharpe among those that beat the market on return there
        ok = [x for x in rows if x["design"]["cagr"] > x["bench_design"]["cagr"]] or rows
        best = max(ok, key=lambda x: (x["design"]["sharpe"], x["design"]["cagr"]))
        w, r, p = best["w"], best["r"], best["params"]
        bt = out["benchmark"]["test"]
        tri = stats(run(w, r, rf, cost=3 * COST)[split_start:], rf)
        late = stats(run(w, r, rf, lag=2)[split_start:], rf)
        near = [x for x in rows if x is not best]
        near_share = float(np.mean([x["test"]["cagr"] > bt["cagr"] for x in near])) if near else 0.0
        const = w.reindex(r.index).ffill().nunique() <= 1
        pval = None if const else float(luck_p(w, r, rf, bench, split_start))
        t = best["test"]
        checks = {"higher return": t["cagr"] > bt["cagr"], "higher Sharpe": t["sharpe"] > bt["sharpe"],
                  "smaller or equal worst drop": t["maxdd"] >= bt["maxdd"],
                  "wins with triple costs": tri["cagr"] > bt["cagr"],
                  "wins one day late": late["cagr"] > bt["cagr"],
                  "nearby settings win (60%+)": near_share >= 0.6,
                  "luck test (p<0.10)": (pval is not None and pval < 0.10)}
        out["candidates"][name] = {"rule": desc, "picked": p, "design": best["design"], "test": t,
                                   "triple_costs": tri, "one_day_late": late, "nearby_share": near_share,
                                   "luck_p": pval, "checks": checks, "passed": int(sum(checks.values())),
                                   "settings_tried": len(rows),
                                   "grid": [{"params": x["params"], "test_cagr": x["test"]["cagr"],
                                             "test_sharpe": x["test"]["sharpe"], "test_maxdd": x["test"]["maxdd"]}
                                            for x in rows]}
        curves[name] = (1 + best["net"][split_start:]).cumprod()
    return out, curves


def evaluate_crypto():
    C, rs, rf, idx = crypto_candidates()
    split_end, split_start = CRYPTO_SPLIT
    out = {"benchmark": {"design": stats(rs[:split_end], rf), "test": stats(rs[split_start:], rf)}, "candidates": {}}
    curves = {"S&P 500 (SPY)": (1 + rs[split_start:]).cumprod()}
    bt = out["benchmark"]["test"]
    for name, (desc, grid, f) in C.items():
        rows = []
        for p in grid:
            r = f(p)
            rows.append({"params": p, "design": stats(r[:split_end], rf), "test": stats(r[split_start:], rf), "r": r})
        rows = [x for x in rows if x["design"] and x["test"]]
        best = max(rows, key=lambda x: (x["design"]["sharpe"], x["design"]["cagr"]))
        near = [x for x in rows if x is not best]
        share = float(np.mean([x["test"]["cagr"] > bt["cagr"] for x in near])) if near else 0.0
        t = best["test"]
        checks = {"higher return": t["cagr"] > bt["cagr"], "higher Sharpe": t["sharpe"] > bt["sharpe"],
                  "smaller or equal worst drop": t["maxdd"] >= bt["maxdd"],
                  "nearby settings win (60%+)": share >= 0.6}
        out["candidates"][name] = {"rule": desc, "picked": best["params"], "design": best["design"], "test": t,
                                   "nearby_share": share, "checks": checks, "passed": int(sum(checks.values())),
                                   "settings_tried": len(rows),
                                   "grid": [{"params": x["params"], "test_cagr": x["test"]["cagr"],
                                             "test_sharpe": x["test"]["sharpe"], "test_maxdd": x["test"]["maxdd"]}
                                            for x in rows]}
        curves[name] = (1 + best["r"][split_start:]).cumprod()
    return out, curves


def validate_leverage_model():
    """Compare the modelled 2x/3x returns with the real funds SSO and UPRO (2010 onward)."""
    y = yahoo()
    if not {"SPY", "SSO", "UPRO"} <= set(y):
        return None
    _, rf = market()
    d = y[["SPY", "SSO", "UPRO"]].dropna()["2010":].pct_change().dropna()
    rfd = rf.reindex(d.index).ffill().fillna(0)
    out = {}
    for t, l in (("SSO", 2.0), ("UPRO", 3.0)):
        model = run(pd.Series(l, d.index), d["SPY"], rfd, lag=0)
        out[t] = {"real": stats(d[t], rfd), "model": stats(model, rfd)}
    return out


def main():
    stocks, sc = evaluate_stocks()
    crypto, cc = evaluate_crypto()
    res = {"stocks": stocks, "crypto": crypto, "leverage_check": validate_leverage_model(),
           "bar": __doc__.split("The bar")[1].split("Stocks are")[0].strip()}
    OUT.mkdir(exist_ok=True)
    (OUT / "beat_spy.json").write_text(json.dumps(res, indent=1, default=float))
    curves = pd.concat({**{f"stocks: {k}": v for k, v in sc.items()}, **{f"crypto: {k}": v for k, v in cc.items()}}, axis=1)
    curves.resample("ME").last().round(4).to_csv(OUT / "beat_spy_curves.csv", index_label="date")
    return res


if __name__ == "__main__":
    r = main()
    for part in ("stocks", "crypto"):
        b = r[part]["benchmark"]["test"]
        print(f"\n== {part}: benchmark test {b['start']}..{b['end']}  {b['cagr']:.1%}/yr  Sharpe {b['sharpe']:.2f}  drop {b['maxdd']:.0%}")
        for n, c in r[part]["candidates"].items():
            t = c["test"]
            print(f"{n:38s} {str(c['picked']):40s} {t['cagr']:6.1%} Sh {t['sharpe']:.2f} DD {t['maxdd']:5.0%}  "
                  f"pass {c['passed']}/{len(c['checks'])}  near {c['nearby_share']:.0%}")
    print(json.dumps(r["leverage_check"], indent=1, default=float)[:800])
