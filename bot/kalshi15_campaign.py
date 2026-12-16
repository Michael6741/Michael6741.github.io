"""Kalshi 15-minute research campaign (Dec 2026): thousands of paper simulations. PAPER ONLY, offline.

Reads the minute-by-minute history (data/kalshi/history15/) and runs four studies:

 1. Calibration map: for every minute (1-14) and every 2c price level, how often that side really won, and
    whether buying it at the ask would have made money after Kalshi's fee. Checked separately in both halves.
 2. Big rule grid: 14 price bands x 14 minutes x 14 filters (time of day, calm/wild market, weekday/weekend,
    the previous window's result, how far the price is from the line) = 2,744 rules per coin. Oldest 60% of days
    pick, newest 40% judge, bootstrap range, and the same grid in a "fair game" copy to count passes by luck.
 3. Walk-forward bot: replays a learning bot week by week. Each week it looks back L weeks, picks its top K rules
    by a score, and trades only those the NEXT week (nothing it trades was used to pick it). 540 settings per coin,
    each also run in the fair-game copy. This is the honest test of "adapt over time".
 4. Bankroll: 2,000 simulated months for the best walk-forward settings, from their out-of-sample weeks.

The fair-game copy re-draws each window's result from Kalshi's own price at minute 14. Kalshi's earlier prices
are fair guesses of that, so in the copy nothing can truly win after fees: whatever "works" there is luck.

  python bot/kalshi15_campaign.py   -> results/kalshi15_campaign.json (+ printed summary)
"""
from __future__ import annotations

import json
import math
import sys
from datetime import datetime, timezone
from itertools import product
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kalshi15_sim as S  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "results" / "kalshi15_campaign.json"
STAKE = 10.0
BANDS = [(0.02, 0.05), (0.05, 0.10), (0.10, 0.20), (0.20, 0.30), (0.30, 0.40), (0.40, 0.50), (0.50, 0.60),
         (0.60, 0.70), (0.70, 0.80), (0.80, 0.88), (0.88, 0.93), (0.93, 0.96), (0.96, 0.98), (0.98, 0.995)]
MINUTES = list(range(1, 15))
FILTERS = ["any", "US day", "US evening", "night/Asia", "calm", "middle vol", "wild", "weekday", "weekend",
           "after same-side window", "after other-side window", "near the line", "mid distance", "far from line"]


def profit_vec(price, win):
    """P$10 bets at `price` (array), win (bool array) -> profit after fee; NaN where no bet is possible."""
    p = np.where((price > 0) & (price < 1), price, np.nan)
    n = np.floor(STAKE / p)
    fee = np.ceil(np.round(0.07 * n * p * (1 - p) * 100, 6)) / 100
    return np.where(win, n, 0) - (n * p + fee)


def arrays(ws):
    W = len(ws)
    yb, ya, sp = (np.full((W, 15), np.nan) for _ in range(3))
    for i, w in enumerate(ws):
        for m in range(1, 15):
            b, a, s, _ = w["m"][m]
            yb[i, m] = np.nan if b is None else b
            ya[i, m] = np.nan if a is None else a
            sp[i, m] = np.nan if s is None else s
    up = np.array([w["up"] for w in ws])
    tgt = np.array([w["target"] for w in ws], float)
    sig = np.array([w["sig1"] or np.nan for w in ws], float)
    hour = np.array([int(w["open"][11:13]) for w in ws])
    dt = [datetime.fromisoformat(w["open"].replace("Z", "+00:00")) for w in ws]
    weekend = np.array([d.weekday() >= 5 for d in dt])
    day = np.array([w["open"][:10] for w in ws])
    week = np.array([(d - dt[0]).days // 7 for d in dt])
    prev = np.array([np.nan if w["prev_up"] is None else float(w["prev_up"]) for w in ws])
    return dict(yb=yb, ya=ya, sp=sp, up=up, tgt=tgt, sig=sig, hour=hour, weekend=weekend, day=day, week=week, prev=prev)


def fair_up(A, seed=17):
    mid = (A["yb"][:, 14] + A["ya"][:, 14]) / 2
    mid = np.where(np.isnan(mid), 0.5, mid)
    return np.random.default_rng(seed).random(len(mid)) < mid


def window_filters(A):
    sig = A["sig"]
    finite = sig[np.isfinite(sig)]
    v1, v2 = (np.quantile(finite, [1 / 3, 2 / 3]) if len(finite) else (0, 0))
    h = A["hour"]
    return {"any": np.ones(len(h), bool), "US day": (h >= 13) & (h < 21), "US evening": (h >= 21) | (h < 1),
            "night/Asia": (h >= 1) & (h < 13), "calm": sig <= v1, "middle vol": (sig > v1) & (sig <= v2), "wild": sig > v2,
            "weekday": ~A["weekend"], "weekend": A["weekend"]}


def rule_profits(A, up):
    """For every rule: profit per window (NaN = no bet). Returns names, list of (m, lo, hi, filter), matrix R x W."""
    wf = window_filters(A)
    names, specs, rows = [], [], []
    for m in MINUTES:
        ya, yb = A["ya"][:, m], A["yb"][:, m]
        na = 1 - yb
        py, pn = profit_vec(ya, up), profit_vec(na, ~up)
        z = np.log(A["sp"][:, m] / A["tgt"]) / (A["sig"] * math.sqrt(15))
        for lo, hi in BANDS:
            iy, ino = (ya >= lo) & (ya < hi), (na >= lo) & (na < hi) & ~((ya >= lo) & (ya < hi))
            prof = np.where(iy, py, np.where(ino, pn, np.nan))
            side_yes = iy
            for f in FILTERS:
                if f in wf:
                    mask = wf[f]
                elif f == "after same-side window":
                    mask = np.isfinite(A["prev"]) & ((A["prev"] == 1) == side_yes)
                elif f == "after other-side window":
                    mask = np.isfinite(A["prev"]) & ((A["prev"] == 1) != side_yes)
                else:
                    az = np.abs(z)
                    mask = {"near the line": az < 0.25, "mid distance": (az >= 0.25) & (az < 0.75), "far from line": az >= 0.75}[f]
                    mask = mask & np.isfinite(az)
                names.append(f"Buy the side priced {int(lo*100) if lo*100 == int(lo*100) else lo*100}-{hi*100:g}c at minute {m}"
                             + ("" if f == "any" else f", {f}"))
                specs.append((m, lo, hi, f))
                rows.append(np.where(mask, prof, np.nan))
    return names, specs, np.vstack(rows)


def boot_lo(x, n=600, rng=np.random.default_rng(1)):
    idx = rng.integers(0, len(x), size=(n, len(x)))
    return float(np.quantile(x[idx].mean(axis=1), 0.025))


def grid(P, train, min_test=100):
    res, passed = [], 0
    for r in range(P.shape[0]):
        x = P[r]
        tr, te = x[train & np.isfinite(x)], x[~train & np.isfinite(x)]
        ok = len(tr) and len(te) >= min_test and tr.sum() > 0 and te.sum() > 0
        lo = boot_lo(te) if ok else None
        p = bool(ok and lo > 0)
        passed += p
        res.append((len(tr), float(tr.sum()) if len(tr) else 0.0, len(te), float(te.sum()) if len(te) else 0.0, lo, p))
    return res, passed


def calibration(A, up, train):
    out = []
    for m in MINUTES:
        for side in ("yes", "no"):
            ask = A["ya"][:, m] if side == "yes" else 1 - A["yb"][:, m]
            win = up if side == "yes" else ~up
            prof = profit_vec(ask, win)
            for b in range(1, 50):
                lo, hi = b * 0.02, b * 0.02 + 0.02
                if lo < 0.5:
                    continue          # each window counted once: the side priced 50c+ (its mirror is the other side)
                sel = (ask >= lo) & (ask < hi) & np.isfinite(prof)
                if sel.sum() < 30:
                    continue
                out.append({"minute": m, "side": side, "price": f"{int(lo*100)}-{int(hi*100)}c", "n": int(sel.sum()),
                            "avg_price": round(float(ask[sel].mean()), 4), "won": round(float(win[sel].mean()), 4),
                            "roi_train": round(float(prof[sel & train].sum() / (STAKE * max(1, (sel & train).sum()))), 4),
                            "roi_test": round(float(prof[sel & ~train].sum() / (STAKE * max(1, (sel & ~train).sum()))), 4)})
    return out


def walk_forward(P, A, specs, fair=False):
    """Week-by-week learning bot for 540 settings. Returns list of results."""
    weeks = A["week"]
    nwk = int(weeks.max()) + 1
    R = P.shape[0]
    S1, N, S2 = np.zeros((R, nwk)), np.zeros((R, nwk)), np.zeros((R, nwk))
    for k in range(nwk):
        x = P[:, weeks == k]
        f = np.isfinite(x)
        S1[:, k], N[:, k], S2[:, k] = np.where(f, x, 0).sum(1), f.sum(1), np.where(f, x * x, 0).sum(1)
    universes = {"all rules": np.ones(R, bool),
                 "no filters": np.array([s[3] == "any" for s in specs]),
                 "favourites (80c+)": np.array([s[1] >= 0.8 for s in specs])}
    out = []
    for L, K, crit, min_n, uni in product((1, 2, 3, 4), (1, 2, 3, 5, 10), ("profit", "per bet", "cautious"), (20, 50, 100),
                                          universes):
        u = universes[uni]
        tot = bets = 0.0
        wk_prof = []
        for k in range(L, nwk):
            s1, n, s2 = S1[:, k - L:k].sum(1), N[:, k - L:k].sum(1), S2[:, k - L:k].sum(1)
            with np.errstate(invalid="ignore", divide="ignore"):
                mean = s1 / n
                sd = np.sqrt(np.maximum(s2 / n - mean ** 2, 0))
                score = {"profit": s1, "per bet": mean, "cautious": mean - 1.65 * sd / np.sqrt(n)}[crit]
            score = np.where(u & (n >= min_n) & np.isfinite(score) & (score > 0), score, -np.inf)
            pick = np.argsort(-score)[:K]
            pick = pick[np.isfinite(score[pick])]
            p = float(S1[pick, k].sum())
            tot += p
            bets += float(N[pick, k].sum())
            wk_prof.append(p)
        out.append({"lookback_weeks": L, "top_k": K, "score": crit, "min_bets": min_n, "universe": uni,
                    "bets": int(bets), "profit": round(tot, 2), "roi": round(tot / (STAKE * bets), 4) if bets else None,
                    "weeks": len(wk_prof), "weeks_up": sum(1 for x in wk_prof if x > 0), "week_profits": [round(x, 2) for x in wk_prof]})
    return out


def bankroll(week_profits, months=2000, rng=np.random.default_rng(9)):
    wp = np.array(week_profits)
    if len(wp) < 3:
        return None
    sims = rng.choice(wp, size=(months, 4)).sum(1)          # a month = 4 random weeks from its out-of-sample weeks
    return {"median_month": round(float(np.median(sims)), 2), "bad_month_5pct": round(float(np.quantile(sims, 0.05)), 2),
            "good_month_95pct": round(float(np.quantile(sims, 0.95)), 2), "chance_losing_month": round(float((sims < 0).mean()), 3)}


def main():
    data = S.load()
    out = {"made": datetime.now(timezone.utc).isoformat(timespec="seconds"), "coins": {}}
    for coin, ws in data.items():
        S.add_features(ws)
        A = arrays(ws)
        days = sorted(set(A["day"]))
        split = days[int(len(days) * 0.6)]
        train = A["day"] < split
        up_fair = fair_up(A)
        names, specs, P = rule_profits(A, A["up"])
        _, _, PF = rule_profits(A, up_fair)
        res, passed = grid(P, train)
        _, lucky = grid(PF, train)
        order = sorted(range(len(res)), key=lambda i: -(res[i][3] / (STAKE * res[i][2])) if res[i][2] >= 100 else 9)
        wf = walk_forward(P, A, specs)
        wff = walk_forward(PF, A, specs, fair=True)
        rois = np.array([x["roi"] for x in wf if x["roi"] is not None])
        frois = np.array([x["roi"] for x in wff if x["roi"] is not None])
        best = sorted((x for x in wf if x["bets"] >= 200), key=lambda x: -x["roi"])[:10]
        for b in best[:5]:
            b["bankroll"] = bankroll(b["week_profits"])
        cal = calibration(A, A["up"], train)
        stable = [c for c in cal if c["roi_train"] > 0 and c["roi_test"] > 0 and c["n"] >= 200]
        c = out["coins"][coin] = {
            "windows": len(ws), "first": ws[0]["open"], "last": ws[-1]["close"], "weeks": int(A["week"].max()) + 1,
            "grid": {"rules": len(res), "passed": passed, "passed_by_luck": lucky,
                     "passed_rules": [{"rule": names[i], "train_n": res[i][0], "train_profit": round(res[i][1], 2),
                                       "test_n": res[i][2], "test_profit": round(res[i][3], 2), "test_lo95": round(res[i][4], 3)}
                                      for i in range(len(res)) if res[i][5]],
                     "best_test": [{"rule": names[i], "test_n": res[i][2], "test_roi": round(res[i][3] / (STAKE * res[i][2]), 4),
                                    "train_roi": round(res[i][1] / (STAKE * max(1, res[i][0])), 4)} for i in order[:12]]},
            "walk_forward": {"settings": len(wf), "median_roi": round(float(np.median(rois)), 4),
                             "share_profitable": round(float((rois > 0).mean()), 3),
                             "fair_game_median_roi": round(float(np.median(frois)), 4),
                             "fair_game_share_profitable": round(float((frois > 0).mean()), 3),
                             "by_universe": {u: {"median_roi": round(float(np.median([x["roi"] for x in wf if x["universe"] == u and x["roi"] is not None])), 4),
                                                 "share_profitable": round(float(np.mean([x["roi"] > 0 for x in wf if x["universe"] == u and x["roi"] is not None])), 3),
                                                 "fair_median_roi": round(float(np.median([x["roi"] for x in wff if x["universe"] == u and x["roi"] is not None])), 4),
                                                 "fair_share_profitable": round(float(np.mean([x["roi"] > 0 for x in wff if x["universe"] == u and x["roi"] is not None])), 3)}
                                             for u in ("all rules", "no filters", "favourites (80c+)")},
                             "best": best, "all": wf},
            "calibration": cal, "calibration_stable_cells": stable}
        g, w = c["grid"], c["walk_forward"]
        print(f"{coin}: {len(ws)} windows, {c['weeks']} weeks")
        print(f"  grid: {g['rules']} rules, {g['passed']} passed, by luck {g['passed_by_luck']}")
        print(f"  walk-forward: {w['settings']} settings, median ROI {w['median_roi']:+.2%}, {w['share_profitable']:.0%} profitable "
              f"(fair game: median {w['fair_game_median_roi']:+.2%}, {w['fair_game_share_profitable']:.0%} profitable)")
        for u, v in w["by_universe"].items():
            print(f"   {u}: median {v['median_roi']:+.2%} ({v['share_profitable']:.0%} profitable) vs fair {v['fair_median_roi']:+.2%} ({v['fair_share_profitable']:.0%})")
        for b in best[:3]:
            print(f"   best wf: L{b['lookback_weeks']} K{b['top_k']} {b['score']} min{b['min_bets']} {b['universe']}: "
                  f"{b['bets']} bets ROI {b['roi']:+.2%}, {b['weeks_up']}/{b['weeks']} weeks up, {b.get('bankroll')}")
        print(f"  calibration cells profitable in both halves (n>=200): {len(stable)} of {len(cal)}")
        for s in stable[:6]:
            print("   ", s)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(out, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
