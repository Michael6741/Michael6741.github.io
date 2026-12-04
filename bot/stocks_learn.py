"""How the stock side learns, without fooling itself.

Two layers, both strictly walk-forward (a decision on date D only uses prices before D):

1. Self-tuning. At the start of every quarter, each agent re-picks its settings: the setting with
   the best return-per-risk (Sharpe) on all history before that quarter. It trades those settings for
   the quarter. Stitching the quarters together gives each agent an honest out-of-sample record.

2. Champion review. Also every quarter, one agent is the "champion": the one whose picks the real
   Alpaca paper account follows. A challenger replaces it only if, over the last 10 years of
   out-of-sample record (at least 3), it clears the same bar the crypto bot uses:
     - higher Sharpe than the champion (by at least 0.05), and
     - a higher Sharpe in most single calendar years of that window (one crash can't decide it), and
     - an equal or smaller worst drop than the S&P 500 had in that window, and
     - still a higher Sharpe with triple trading costs, and trading one day late, and
     - its settings in general (the median of its whole grid) also beat the champion: no lucky setting.
   The S&P 500 buy-and-hold agent is the starting champion: the system has to earn every move away from it.

3. Learning check. The champion-switching process is itself judged like an agent: the Alpaca account
   follows a champion other than the S&P 500 only if the switching process's own replayed record
   (last 10 years) has a higher Sharpe than holding the S&P 500. Otherwise it holds the S&P 500.

Run on all history since 2005, this module also tests the learning itself: the stitched
record of "whatever the champion was at the time" against simply holding the S&P 500.
"""
import json, sys, time
from pathlib import Path
import numpy as np, pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
import stocks_engine as E
import stocks_agents as A

FIRST_OOS = "2008-01-01"      # self-tuning needs ~2 years of history before its first pick
FIRST_REVIEW = "2011-01-01"   # champion reviews need 3 years of out-of-sample records
WINDOW_YEARS = 10
MIN_YEARS = 3
MARGIN = 0.05
DD_VS_MARKET = True           # see review()
CONSISTENCY = True            # must also beat the champion in most single years of the window


def run_grid(m, log=print):
    """Net daily returns for every agent x setting: normal, triple costs, one day late."""
    out = {}
    for key, (name, fn, g, fam, rule) in A.AGENTS.items():
        t = time.time(); cols = {"n": {}, "x3": {}, "late": {}, "turn": {}}
        for p in A.grid(key):
            W = fn(m, **p)
            g1, t1 = E.simulate(m, W, lag=1)
            g2, t2 = E.simulate(m, W, lag=2)
            lab = A.label(p)
            cols["n"][lab] = E.net(g1, t1); cols["x3"][lab] = E.net(g1, t1, 3 * E.COST)
            cols["late"][lab] = E.net(g2, t2); cols["turn"][lab] = t1
        out[key] = {k: pd.DataFrame(v) for k, v in cols.items()}
        log(f"  {name}: {len(A.grid(key))} settings in {time.time() - t:.1f}s")
    return out


def sharpe(r):
    r = r.dropna()
    return float(r.mean() / r.std() * np.sqrt(252)) if len(r) > 40 and r.std() > 0 else np.nan


def quarters(idx, start):
    q = pd.Series(idx, index=idx).groupby(idx.to_period("Q")).min()
    return [d for d in q if d >= pd.Timestamp(start)]


def self_tune(grid, dates):
    """Per agent: the setting picked at each quarter start + stitched out-of-sample returns."""
    res = {}
    qs = quarters(dates, FIRST_OOS)
    for key, G in grid.items():
        N = G["n"]; picks = []
        rec = {k: pd.Series(np.nan, index=dates) for k in ("n", "x3", "late")}
        for i, q in enumerate(qs):
            end = qs[i + 1] if i + 1 < len(qs) else dates[-1] + pd.Timedelta(days=1)
            hist = N[N.index < q]
            sh = hist.apply(sharpe)
            best = sh.idxmax() if sh.notna().any() else N.columns[0]
            picks.append({"from": str(q.date()), "setting": best, "train_sharpe": round(float(sh.max()), 3)})
            sl = (dates >= q) & (dates < end)
            for k in rec:
                rec[k][sl] = G[k][best][sl]
            if i and picks[-2]["setting"] != best:            # cost of switching settings
                d0 = dates[sl][0]
                rec["n"][d0] -= E.COST; rec["late"][d0] -= E.COST; rec["x3"][d0] -= 3 * E.COST
        res[key] = {"picks": picks, **rec}
    return res


def window_stats(r, q):
    lo = q - pd.DateOffset(years=WINDOW_YEARS)
    w = r[(r.index >= lo) & (r.index < q)].dropna()
    return w


def review(tuned, grid, q, champ):
    """One champion review at date q. Returns (new champion, table of all candidates)."""
    cw = window_stats(tuned[champ]["n"], q)
    c_sh = sharpe(cw); c_dd = E.stats(cw)["maxdd"]
    if DD_VS_MARKET:                       # worst drop judged against the S&P 500, not the champion
        c_dd = E.stats(window_stats(tuned["spy"]["n"], q))["maxdd"]
    rows = []
    for key in tuned:
        if key in (A.RESEARCH_ONLY | A.ON_TRIAL) and key != champ:
            continue
        w = window_stats(tuned[key]["n"], q)
        if len(w) < MIN_YEARS * 250:
            continue
        s = E.stats(w)
        x3 = sharpe(window_stats(tuned[key]["x3"], q)); late = sharpe(window_stats(tuned[key]["late"], q))
        lo = q - pd.DateOffset(years=WINDOW_YEARS)
        G = grid[key]["n"]; G = G[(G.index >= lo) & (G.index < q)]
        med = float(np.nanmedian(G.apply(sharpe).values))
        yrs = pd.DataFrame({"a": w, "c": cw}).dropna()
        ys = yrs.groupby(yrs.index.year).apply(lambda f: (sharpe(f["a"]) or 0) > (sharpe(f["c"]) or 0)
                                               if len(f) > 120 else np.nan).dropna()
        most = float(ys.mean()) if len(ys) else 0.0
        checks = {"sharpe": s["sharpe"] > c_sh + MARGIN,
                  "most_years": (most > 0.5) if CONSISTENCY else True, "drop": s["maxdd"] >= c_dd - 1e-9,
                  "triple_costs": x3 > c_sh, "one_day_late": late > c_sh, "nearby_settings": med > c_sh}
        rows.append({"agent": key, "sharpe": round(s["sharpe"], 3), "cagr": round(s["cagr"], 4),
                     "maxdd": round(s["maxdd"], 4), "sharpe_x3": round(x3, 3), "sharpe_late": round(late, 3),
                     "sharpe_grid_median": round(med, 3), "years_won": round(most, 2), "champion": key == champ,
                     "passes": key != champ and all(checks.values()),
                     "failed": [k for k, v in checks.items() if not v] if key != champ else []})
    ok = [r for r in rows if r["passes"]]
    new = max(ok, key=lambda r: r["sharpe"])["agent"] if ok else champ
    return new, rows


def run_history(tuned, grid, dates, start_champ="spy"):
    """Replay the whole learning process quarter by quarter. Returns history + stitched record."""
    champ = start_champ; hist = []
    rec = pd.Series(np.nan, index=dates)
    qs = quarters(dates, FIRST_REVIEW)
    for i, q in enumerate(qs):
        new, rows = review(tuned, grid, q, champ)
        end = qs[i + 1] if i + 1 < len(qs) else dates[-1] + pd.Timedelta(days=1)
        sl = (dates >= q) & (dates < end)
        rec[sl] = tuned[new]["n"][sl]
        if new != champ:
            rec[dates[sl][0]] -= 2 * E.COST                       # sell the old portfolio, buy the new
        hist.append({"date": str(q.date()), "champion_before": champ, "champion_after": new,
                     "changed": new != champ, "candidates": rows,
                     "setting": next(p["setting"] for p in reversed(tuned[new]["picks"]) if p["from"] <= str(q.date()))})
        champ = new
    return hist, rec


VARIANTS = [  # (label, window years, drop judged vs S&P 500?, most-years check?)
    ("First draft: 5-year window, drop vs champion", 5, False, False),
    ("5-year window, drop vs champion, most years", 5, False, True),
    ("5-year window, drop vs S&P 500, most years", 5, True, True),
    ("10-year window, drop vs champion, most years", 10, False, True),
    ("10-year window, drop vs S&P 500, most years (in use)", 10, True, True),
    ("All history, drop vs S&P 500, most years", 99, True, True),
]


def test_variants(tuned, grid, dates, since=FIRST_REVIEW):
    """Replay the learning with each version of the bar. Used for the 'Testing the learning rule' note."""
    global WINDOW_YEARS, DD_VS_MARKET, CONSISTENCY
    keep = (WINDOW_YEARS, DD_VS_MARKET, CONSISTENCY); out = []
    for lab, wy, dd, cons in VARIANTS:
        WINDOW_YEARS, DD_VS_MARKET, CONSISTENCY = wy, dd, cons
        h, rec = run_history(tuned, grid, dates)
        s = E.stats(rec[rec.index >= since])
        out.append({"rule": lab, "cagr": s["cagr"], "sharpe": s["sharpe"], "maxdd": s["maxdd"],
                    "switches": sum(x["changed"] for x in h),
                    "champion_now": h[-1]["champion_after"]})
    WINDOW_YEARS, DD_VS_MARKET, CONSISTENCY = keep
    return out


def follow_decision(rec, tuned, champ, end):
    """Layer 3: does the switching process itself beat holding the S&P 500 over the last 10 years?"""
    lo = end - pd.DateOffset(years=10)
    sys_r = rec[(rec.index >= lo)].dropna(); spy_r = tuned["spy"]["n"][(rec.index >= lo)].dropna()
    s_sys, s_spy = sharpe(sys_r), sharpe(spy_r)
    trusted = bool(s_sys > s_spy)
    follow = champ if (champ == "spy" or trusted) else "spy"
    return follow, {"system_sharpe_10y": round(s_sys, 3), "spy_sharpe_10y": round(s_spy, 3), "trusted": trusted}


if __name__ == "__main__":
    m = E.Market()
    t = time.time(); G = run_grid(m); print("grid", round(time.time() - t))
    T = self_tune(G, m.dates)
    hist, rec = run_history(T, G, m.dates)
    for h in hist:
        if h["changed"]:
            print(h["date"], h["champion_before"], "->", h["champion_after"], h["setting"])
    s0 = "2011-01-01"
    def show(n, r): print(f"{n:28s}", {k: round(v, 3) for k, v in E.stats(r[r.index >= s0]).items()})
    show("LEARNING SYSTEM", rec)
    for k in T:
        show(A.AGENTS[k][0] + " (self-tuned)", T[k]["n"])
