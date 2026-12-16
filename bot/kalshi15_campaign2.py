"""Kalshi 15-minute campaign, part 2: cross-coin signals and "could we even see an edge?" PAPER ONLY, offline.

 5. Cross-coin: Bitcoin and Ether move together. At minute m, if Kalshi already rates ETH strongly over (or under)
    its line while BTC is still close to a coin flip, does BTC follow more often than BTC's own price says? (And
    the other way round.) 4 thresholds x 3 bands x 11 minutes x 2 directions = 264 rules per coin, train/test + luck.
 6. Power check (2,400 simulated markets): plant a known edge of 1, 2, 3 or 5 cents in a copy of the real data
    (one rule's side wins that much more often than its price says; everything else fair), run our usual test,
    and count how often the test finds it. This says how small an edge our ~45 days of data could detect.

  python bot/kalshi15_campaign2.py   -> results/kalshi15_campaign2.json
"""
from __future__ import annotations

import json
import sys
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kalshi15_campaign as C  # noqa: E402
import kalshi15_sim as S  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "results" / "kalshi15_campaign2.json"


def aligned(data):
    """BTC and ETH windows that share an open time."""
    b = {w["open"]: w for w in data["BTC"]}
    e = {w["open"]: w for w in data["ETH"]}
    keys = sorted(set(b) & set(e))
    return [b[k] for k in keys], [e[k] for k in keys]


def test_rule(prof, train, min_test=100):
    f = np.isfinite(prof)
    tr, te = prof[train & f], prof[~train & f]
    ok = len(tr) and len(te) >= min_test and tr.sum() > 0 and te.sum() > 0
    lo = C.boot_lo(te, 400) if ok else None
    return bool(ok and lo > 0), len(te), float(te.sum()) if len(te) else 0.0, len(tr), float(tr.sum()) if len(tr) else 0.0


def cross(A, B, up, train):
    """Rules on coin A using coin B's Kalshi price as the signal."""
    out = []
    for m in range(3, 14):
        ya, yb = A["ya"][:, m], A["yb"][:, m]
        bm = (B["yb"][:, m] + B["ya"][:, m]) / 2
        own_mid = (ya + yb) / 2
        for lo, hi in ((0.35, 0.65), (0.25, 0.75), (0.45, 0.55)):
            near = (own_mid >= lo) & (own_mid <= hi)
            for th in (0.7, 0.8, 0.9, 0.95):
                for direction in ("follow", "fade"):
                    b_over, b_under = bm >= th, bm <= 1 - th
                    buy_yes = (b_over if direction == "follow" else b_under) & near
                    buy_no = (b_under if direction == "follow" else b_over) & near
                    prof = np.where(buy_yes, C.profit_vec(ya, up), np.where(buy_no, C.profit_vec(1 - yb, ~up), np.nan))
                    p, n, tp, trn, trp = test_rule(prof, train)
                    out.append({"rule": f"minute {m}: other coin rated {th:.0%}+ one way, this coin {lo:.0%}-{hi:.0%}: {direction}",
                                "passed": p, "test_n": n, "test_roi": round(tp / (10 * n), 4) if n else None,
                                "train_n": trn, "train_roi": round(trp / (10 * trn), 4) if trn else None})
    return out


def power(A, train, rule=(12, 0.92, 0.97), edges=(0.01, 0.02, 0.03, 0.05), runs=150, seed=31):
    """Plant an edge for one rule and see how often our test (train>0, test>0, 100+ test bets, bootstrap>0) finds it."""
    m, lo, hi = rule
    rng = np.random.default_rng(seed)
    ya, yb = A["ya"][:, m], A["yb"][:, m]
    na = 1 - yb
    iy, ino = (ya >= lo) & (ya < hi), (na >= lo) & (na < hi) & ~((ya >= lo) & (ya < hi))
    mid14 = np.nan_to_num((A["yb"][:, 14] + A["ya"][:, 14]) / 2, nan=0.5)
    res = {}
    for e in edges:
        found = 0
        for _ in range(runs):
            u = rng.random(len(ya))
            up = u < mid14                                        # fair world
            # in the rule's windows, the bought side wins with probability (its ask + e)
            up = np.where(iy, u < np.clip(ya + e, 0, 1), up)
            up = np.where(ino, u >= np.clip(na + e, 0, 1), up)   # NO side wins when up is False
            prof = np.where(iy, C.profit_vec(ya, up), np.where(ino, C.profit_vec(na, ~up), np.nan))
            found += test_rule(prof, train)[0]
        res[f"{int(e*100)}c"] = round(found / runs, 3)
    n = int((iy | ino).sum())
    return {"rule": f"buy the side priced {lo*100:g}-{hi*100:g}c at minute {m}", "chances": n, "found_share": res, "runs_each": runs}


def main():
    data = S.load()
    for ws in data.values():
        S.add_features(ws)
    bw, ew = aligned(data)
    AB, AE = C.arrays(bw), C.arrays(ew)
    days = sorted(set(AB["day"]))
    train = AB["day"] < days[int(len(days) * 0.6)]
    out = {"made": datetime.now(timezone.utc).isoformat(timespec="seconds"), "windows": len(bw), "cross": {}, "power": {}}
    for coin, A, B in (("BTC", AB, AE), ("ETH", AE, AB)):
        real = cross(A, B, A["up"], train)
        fair = cross(A, B, C.fair_up(A, seed=41), train)
        best = sorted((x for x in real if x["test_n"] >= 100), key=lambda x: -x["test_roi"])
        out["cross"][coin] = {"rules": len(real), "passed": [x for x in real if x["passed"]],
                              "passed_by_luck": sum(x["passed"] for x in fair), "best": best[:8],
                              "share_profitable_in_test": round(float(np.mean([x["test_roi"] > 0 for x in real if x["test_n"] >= 100])), 3)}
        c = out["cross"][coin]
        print(f"{coin} cross-coin: {c['rules']} rules, {len(c['passed'])} passed (luck {c['passed_by_luck']}), "
              f"{c['share_profitable_in_test']:.0%} of rules profitable in test")
        for x in best[:3]:
            print("   ", x)
        pw = [power(A, train, rule=r) for r in ((12, 0.92, 0.97), (11, 0.97, 0.995), (5, 0.45, 0.55), (8, 0.75, 0.85))]
        out["power"][coin] = pw
        for p in pw:
            print(f"   power {coin} {p['rule']} ({p['chances']} chances): {p['found_share']}")
    OUT.write_text(json.dumps(out, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
