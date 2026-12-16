"""Research round 2 on Kalshi's 15-minute BTC/ETH markets: paper-trade simulations beyond "buy and hold to the end".

Uses the minute-by-minute history (data/kalshi/history15/) and the same fair-test rules as bot/kalshi15_sim.py:
real prices, Kalshi's fees, only information visible at that minute, oldest 60% of days to pick / newest 40% to
judge, bootstrap range, and a luck check. PAPER ONLY.

Studies:
 A. Selling early: buy at minute m, then sell back at Kalshi's bid when the price has risen by +X (take profit)
    or fallen by -Y (stop loss), else hold to the end. Selling pays a taker fee too.
 B. Limit orders: instead of paying the ask, offer to buy at the current bid and wait. Counted as filled only if
    a later minute's ask drops BELOW our price (someone really sold through us). Fee: maker fee 0.0175 x C x P x (1-P)
    (Kalshi's maker formula; many markets charge none, so this is the cautious case).
 C. Kalshi price momentum: if YES moved by 10c+ over the last 2 minutes, follow (buy the side that rose) or fade.
 D. When does it work? The late-favourite idea (buy the 90-99c side at minutes 10-12) split by time of day (US
    hours vs night/Asia) and by calm vs wild markets (window volatility).
 E. Bankroll: for every rule the learning loop has on, 1,000 simulated months built by resampling its test-period
    bets: typical month, chance of a losing month, worst drawdown.

  python bot/kalshi15_research.py   -> results/kalshi15_research.json (+ a printed summary)
"""
from __future__ import annotations

import json
import math
import random
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kalshi15_sim as S  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "results" / "kalshi15_research.json"
RULES = ROOT / "data" / "kalshi" / "rules15.json"
STAKE = S.STAKE


def maker_fee(n, p):
    return math.ceil(round(0.0175 * n * p * (1 - p) * 100, 6)) / 100


def quotes(w, m):
    yb, ya, s, _ = w["m"][m]
    if yb is None or ya is None or ya <= 0 or yb >= 1:
        return None
    return yb, ya, 1 - ya, 1 - yb       # yes_bid, yes_ask, no_bid, no_ask


def side_px(q, side, what):
    yb, ya, nb, na = q
    return {("yes", "ask"): ya, ("yes", "bid"): yb, ("no", "ask"): na, ("no", "bid"): nb}[(side, what)]


# ------------------------------------------------------------------ A. selling early
def trade_exit(w, m, side, tp, sl):
    q = quotes(w, m)
    if not q:
        return None
    px = side_px(q, side, "ask")
    if not 0.05 <= px <= 0.95:
        return None
    n = math.floor(STAKE / px)
    cost = n * px + S.fee(n, px)
    for k in range(m + 1, 15):
        qk = quotes(w, k)
        if not qk:
            continue
        bid = side_px(qk, side, "bid")
        if (tp and bid >= px + tp) or (sl and bid <= px - sl):
            return n * bid - S.fee(n, bid) - cost if bid > 0 else -cost
    win = w["up"] if side == "yes" else not w["up"]
    return (n if win else 0) - cost


def study_exits(ws, split):
    out = []
    for m in (1, 3, 5, 8):
        for pick in ("fav", "dog"):
            for tp, sl in ((0.05, 0), (0.10, 0), (0.20, 0), (0, 0.10), (0, 0.20), (0.10, 0.10), (0.20, 0.20), (0, 0)):
                def run(w):
                    q = quotes(w, m)
                    if not q:
                        return None
                    fav = "yes" if q[0] + q[1] >= 1 else "no"
                    side = fav if pick == "fav" else ("no" if fav == "yes" else "yes")
                    return trade_exit(w, m, side, tp, sl)
                name = (f"Buy the {'favourite' if pick == 'fav' else 'underdog'} at minute {m}, "
                        + (f"take profit +{int(tp*100)}c " if tp else "") + (f"stop loss -{int(sl*100)}c" if sl else "")
                        + ("hold to the end" if not tp and not sl else ""))
                out.append(score(name, "exit", ws, split, run))
    return out


# ------------------------------------------------------------------ B. limit orders at the bid
def study_limits(ws, split):
    out = []
    for m in (1, 3, 5, 8, 11):
        for lo, hi in ((0.05, 0.25), (0.25, 0.45), (0.45, 0.55), (0.55, 0.75), (0.75, 0.92), (0.92, 0.99)):
            def run(w, m=m, lo=lo, hi=hi):
                q = quotes(w, m)
                if not q:
                    return None
                for side in ("yes", "no"):
                    L = side_px(q, side, "bid")
                    if not lo <= L < hi:
                        continue
                    for k in range(m + 1, 15):
                        qk = quotes(w, k)
                        if qk and side_px(qk, side, "ask") < L:           # traded through our price: filled
                            n = math.floor(STAKE / L)
                            cost = n * L + maker_fee(n, L)
                            win = w["up"] if side == "yes" else not w["up"]
                            return (n if win else 0) - cost
                    return None                                            # never filled: no bet
                return None
            out.append(score(f"Limit order at the bid ({int(lo*100)}-{int(hi*100)}c) from minute {m}", "limit", ws, split, run))
    return out


# ------------------------------------------------------------------ C. Kalshi price momentum
def study_momentum(ws, split):
    out = []
    for m in (3, 5, 8, 11, 13):
        for jump in (0.10, 0.20):
            for mode in ("follow", "fade"):
                def run(w, m=m, jump=jump, mode=mode):
                    q, q0 = quotes(w, m), quotes(w, m - 2)
                    if not q or not q0:
                        return None
                    mv = (q[0] + q[1]) / 2 - (q0[0] + q0[1]) / 2
                    if abs(mv) < jump:
                        return None
                    side = "yes" if (mv > 0) == (mode == "follow") else "no"
                    px = side_px(q, side, "ask")
                    win = w["up"] if side == "yes" else not w["up"]
                    return S.bet(px, win) if 0.03 <= px <= 0.97 else None
                out.append(score(f"{mode.title()} a {int(jump*100)}c+ Kalshi price move over minutes {m-2}-{m}",
                                 "momentum", ws, split, run))
    return out


# ------------------------------------------------------------------ D. when does the late favourite work?
def study_when(ws):
    groups = {}
    vols = sorted(w["sig1"] for w in ws if w.get("sig1"))
    v1, v2 = (vols[len(vols) // 3], vols[2 * len(vols) // 3]) if vols else (0, 0)
    for w in ws:
        for m in (10, 11, 12):
            q = quotes(w, m)
            if not q:
                continue
            for side in ("yes", "no"):
                px = side_px(q, side, "ask")
                if 0.90 <= px < 0.995:
                    win = w["up"] if side == "yes" else not w["up"]
                    p = S.bet(px, win)
                    h = int(w["open"][11:13])
                    tod = "US day (13-21 UTC)" if 13 <= h < 21 else "US evening (21-01 UTC)" if h >= 21 or h < 1 else "night/Asia (01-13 UTC)"
                    vol = "no vol data" if not w.get("sig1") else "calm third" if w["sig1"] <= v1 else "middle third" if w["sig1"] <= v2 else "wild third"
                    wk = "weekend" if datetime.fromisoformat(w["open"].replace("Z", "+00:00")).weekday() >= 5 else "weekday"
                    for g in (tod, vol, wk):
                        groups.setdefault(g, []).append(p)
    return {g: {**S.summary(xs), "lo95_per_bet": S.boot_lo(xs) if len(xs) > 30 else None} for g, xs in sorted(groups.items())}


# ------------------------------------------------------------------ scoring
def score(name, family, ws, split, run, luck=False):
    tr, te = [], []
    for w in ws:
        p = run(w)
        if p is None:
            continue
        (tr if w["open"] < split else te).append(p)
    lo = S.boot_lo(te) if len(te) >= S.MIN_TEST else None
    passed = bool(tr and te and sum(tr) > 0 and sum(te) > 0 and lo is not None and lo > 0)
    return {"rule": name, "family": family, "train": S.summary(tr), "test": S.summary(te),
            "test_lo95_per_bet": None if lo is None else round(lo, 3), "passed": passed}


# ------------------------------------------------------------------ E. bankroll months
def bankroll(ws, split, r, months=1000, seed=3):
    xs, days = [], set()
    for w in ws:
        if w["open"] < split:
            continue
        days.add(w["open"][:10])
        d = S.decide(r, w)
        if d:
            p = S.bet(d[1], w["up"] if d[0] == "yes" else not w["up"])
            if p is not None:
                xs.append(p)
    if len(xs) < 20 or not days:
        return None
    per_month = round(len(xs) / len(days) * 30)
    rnd = random.Random(seed)
    totals, dds = [], []
    for _ in range(months):
        eq = peak = dd = 0.0
        for _ in range(per_month):
            eq += rnd.choice(xs)
            peak = max(peak, eq)
            dd = min(dd, eq - peak)
        totals.append(eq)
        dds.append(dd)
    totals.sort()
    dds.sort()
    return {"bets_per_month": per_month, "median_month": round(totals[months // 2], 2),
            "bad_month_5pct": round(totals[months // 20], 2), "good_month_95pct": round(totals[-months // 20], 2),
            "chance_losing_month": round(sum(t < 0 for t in totals) / months, 3),
            "typical_worst_drawdown": round(dds[months // 2], 2), "test_bets": len(xs)}


def main():
    data = S.load()
    rules = json.loads(RULES.read_text(encoding="utf-8"))["rules"] if RULES.exists() else []
    out = {"made": datetime.now(timezone.utc).isoformat(timespec="seconds"), "stake": STAKE, "coins": {}}
    for coin, ws in data.items():
        S.add_features(ws)
        days = sorted({w["open"][:10] for w in ws})
        split = days[int(len(days) * S.TRAIN_FRAC)]
        res = study_exits(ws, split) + study_limits(ws, split) + study_momentum(ws, split)
        # luck check: the same rules on a copy where each window's result is re-drawn from Kalshi's own mid price at
        # minute 14. Kalshi's earlier prices are fair guesses of that last price, so in this copy every price is fair
        # and nothing can truly win after fees. How many rules still "pass" there by luck?
        rnd = random.Random(5)
        fake = []
        for w in ws:
            q = quotes(w, 14)
            p = (q[0] + q[1]) / 2 if q else 0.5
            fake.append({**w, "up": rnd.random() < p})
        lucky = sum(x["passed"] for x in study_exits(fake, split) + study_limits(fake, split) + study_momentum(fake, split))
        fam = {}
        for x in res:
            f = fam.setdefault(x["family"], {"rules": 0, "bets": 0, "profit": 0.0, "passed": 0})
            f["rules"] += 1
            f["bets"] += x["test"]["n"]
            f["profit"] += x["test"].get("profit", 0)
            f["passed"] += x["passed"]
        for f in fam.values():
            f["roi"] = round(f["profit"] / (STAKE * f["bets"]), 4) if f["bets"] else None
            f["profit"] = round(f["profit"], 2)
        ranked = sorted((x for x in res if x["test"]["n"] >= S.MIN_TEST), key=lambda x: -x["test"]["roi"])
        bank = {}
        for r in rules:
            if r["coin"] == coin and r["kind"] == "band":
                b = bankroll(ws, split, r)
                if b:
                    bank[r["name"] + (" (on)" if r["status"] == "active" else " (retired)")] = b
        out["coins"][coin] = {"windows": len(ws), "split": split, "rules": len(res), "passed": [x for x in res if x["passed"]],
                              "passed_by_luck": lucky, "families": fam, "best": ranked[:8], "worst": ranked[-4:],
                              "when_late_favourite": study_when(ws), "bankroll": bank, "all": res}
        c = out["coins"][coin]
        print(f"{coin}: {len(res)} rules, {len(c['passed'])} passed (luck alone: {lucky})")
        for k, f in fam.items():
            print(f"   {k}: {f['rules']} rules, test ROI {f['roi']:+.1%}, {f['passed']} passed")
        for x in ranked[:4]:
            print(f"   best: {x['rule']}: test {x['test']['n']} bets ROI {x['test']['roi']:+.1%} (train {x['train'].get('roi', 0):+.1%})")
        for g, v in c["when_late_favourite"].items():
            print(f"   late favourite, {g}: {v['n']} bets, ROI {v.get('roi', 0):+.2%}")
        for k, b in bank.items():
            print(f"   bankroll {k}: {b}")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(out, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
