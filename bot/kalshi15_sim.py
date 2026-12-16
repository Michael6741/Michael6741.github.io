"""Simulations on Kalshi's 15-minute Bitcoin and Ether markets (KXBTC15M, KXETH15M). Paper only.

Replays every saved window minute by minute (data/kalshi/history15/, from kalshi15_history.py) and asks, for
hundreds of simple betting rules: "if you had bought P$10 of YES or NO at Kalshi's real asking price, at that
minute, knowing only what was visible then, and paid Kalshi's fee, would you have made money?"

Fair-test rules (the same as the other Kalshi simulation, see vault/Rules/How the bot learns.md):
- Only information visible at the moment of the bet: Kalshi's bid/ask at the end of minute m, Coinbase's price
  at the end of minute m, and price history before it. The result is only used to score the bet.
- Buy at the ASK (what you would really pay), plus Kalshi's fee: 7% x contracts x price x (1 - price), rounded up.
- Split by time: the earliest 60% of days pick the rules ("train"), the last 40% are the exam ("test").
  A rule counts only if it makes money in BOTH, has 100+ test bets, and its test profit is still above zero
  at the cautious end of a 95% bootstrap range. With hundreds of rules some look good by luck; we report how
  many would pass if Kalshi's prices were exactly fair and fee-free (a luck test), so a pass can be judged against luck.

  python bot/kalshi15_sim.py            -> results/kalshi15_sim.json (+ prints a summary)
  python bot/kalshi15_sim.py --forward  -> hourly: follows the CANDIDATES on new windows only (results/kalshi15_forward.json)
"""
from __future__ import annotations

import csv
import gzip
import json
import math
import random
import sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HDIR = ROOT / "data" / "kalshi" / "history15"
OUT = ROOT / "results" / "kalshi15_sim.json"
STAKE = 10.0
TRAIN_FRAC = 0.6
MIN_TEST = 100
LUCK_RUNS = 5
FORWARD = ROOT / "results" / "kalshi15_forward.json"
FORWARD_NOTE = ROOT / "vault" / "Predictions" / "Kalshi 15-minute forward test.md"
FORWARD_FROM = "2026-12-16T00:00:00Z"   # windows after this were never seen by the simulation: a true exam
# Rules that passed the Dec 2026 simulation, followed on new windows only (paper, nothing is placed).
CANDIDATES = [
    {"name": "Late favourite: buy the side priced 92-97c at minute 12", "kind": "band", "m": 12, "lo": 0.92, "hi": 0.97},
    {"name": "Late near-certainty: buy the side priced 97-99c at minute 11", "kind": "band", "m": 11, "lo": 0.97, "hi": 0.995},
    {"name": "Underdog: buy the side priced 25-40c at minute 11", "kind": "band", "m": 11, "lo": 0.25, "hi": 0.40},
]


def fee(contracts, price):
    return math.ceil(round(0.07 * contracts * price * (1 - price) * 100, 6)) / 100


def bet(price, win, with_fee=True):
    """P$10 at `price` (dollars per contract). Returns profit after fee."""
    if not price or price <= 0 or price >= 1:
        return None
    n = math.floor(STAKE / price)
    if n < 1:
        return None
    cost = n * price + (fee(n, price) if with_fee else 0)
    return (n if win else 0) - cost


def Phi(z):
    return 0.5 * (1 + math.erf(z / math.sqrt(2)))


def f(v):
    try:
        return None if v in (None, "") else float(v)
    except ValueError:
        return None


# ------------------------------------------------------------------ data
def load():
    """windows[coin] = list of dicts (sorted by open): target, result, minutes[1..15] -> (bid, ask, spot)."""
    W = defaultdict(dict)
    for fp in sorted(HDIR.glob("*.csv.gz")):
        coin = fp.name.split("_")[0]
        with gzip.open(fp, "rt", encoding="utf-8", newline="") as fh:
            for r in csv.DictReader(fh):
                w = W[coin].setdefault(r["ticker"], {"ticker": r["ticker"], "coin": coin, "open": r["open_utc"],
                                                      "close": r["close_utc"], "target": f(r["target"]),
                                                      "final": f(r["final"]), "up": r["result"] == "yes", "m": {}})
                w["m"][int(r["minute"])] = (f(r["yes_bid"]), f(r["yes_ask"]), f(r["spot"]), f(r["volume"]) or 0)
    out = {}
    for coin, d in W.items():
        ws = sorted((w for w in d.values() if w["target"]), key=lambda w: w["open"])
        # carry the last known quote/spot forward through minutes with no candle
        for w in ws:
            last = (None, None, None, 0)
            for m in range(1, 16):
                q = w["m"].get(m) or (None, None, None, 0)
                q = tuple(q[i] if q[i] is not None else (last[i] if i < 3 else 0) for i in range(4))
                w["m"][m] = q
                last = q
        out[coin] = ws
    return out


def add_features(ws):
    """Per window: previous result, and a volatility estimate from the 8 hours of Coinbase minutes before it."""
    spots = []           # rolling list of 1-minute log returns from earlier windows
    prev_up = None
    for w in ws:
        r = spots[-480:]
        if len(r) >= 120:
            m = sum(r) / len(r)
            w["sig1"] = math.sqrt(sum((x - m) ** 2 for x in r) / (len(r) - 1))   # per-minute st.dev.
        else:
            w["sig1"] = None
        w["prev_up"] = prev_up
        prev_up = w["up"]
        px = [w["m"][m][2] for m in range(1, 16)]
        for a, b in zip(px, px[1:]):
            if a and b:
                spots.append(math.log(b / a))
    return ws


def model_p(w, m):
    """Our chance the window ends at/over the target, from Coinbase's price at minute m and recent volatility."""
    s = w["m"][m][2]
    if not s or not w["sig1"] or not w["target"]:
        return None
    left = 15 - m + 0.5          # Kalshi's final is a 60-second average, roughly half a minute before the close
    return Phi(math.log(s / w["target"]) / (w["sig1"] * math.sqrt(max(left, 0.5))))


# ------------------------------------------------------------------ rules
def rules():
    R = []
    mins = [1, 2, 3, 5, 7, 9, 11, 12, 13, 14]
    bands = [(0.03, 0.10), (0.10, 0.25), (0.25, 0.40), (0.40, 0.60), (0.60, 0.75), (0.75, 0.85), (0.85, 0.92),
             (0.92, 0.97), (0.97, 0.995)]
    for m in mins:
        for lo, hi in bands:
            # buy whichever side's ask is in the band (favourites when the band is high, long shots when low)
            R.append({"name": f"Buy the side priced {int(lo*100)}-{int(hi*100)}c at minute {m}", "kind": "band",
                      "m": m, "lo": lo, "hi": hi})
        for e in (0.02, 0.05, 0.10):
            R.append({"name": f"Volatility model beats Kalshi's ask by {int(e*100)}c+ at minute {m}", "kind": "model",
                      "m": m, "edge": e})
    for m in (1, 2, 3):
        for side in ("momentum", "reversal"):
            R.append({"name": f"{side.title()}: bet on last window's direction{' again' if side == 'momentum' else ' flipping'} at minute {m}",
                      "kind": side, "m": m})
    for m in (5, 8, 11, 13, 14):
        for k in (0.5, 1.0, 1.5, 2.0):
            R.append({"name": f"Follow the price: {k} typical moves over/under target at minute {m}, buy that side if ask < 0.97",
                      "kind": "follow", "m": m, "k": k})
            R.append({"name": f"Fade the price: {k} typical moves over/under target at minute {m}, buy the other side if ask > 0.03",
                      "kind": "fade", "m": m, "k": k})
    for m in (1, 3, 5):
        R.append({"name": f"Always YES (up) at minute {m}", "kind": "yes", "m": m})
        R.append({"name": f"Always NO (down) at minute {m}", "kind": "no", "m": m})
    return R


def decide(rule, w):
    """('yes'|'no', price) or None. Only uses data visible at minute rule['m']."""
    m = rule["m"]
    yb, ya, s, _ = w["m"][m]
    if yb is None or ya is None or ya <= 0 or yb >= 1:
        return None
    na = 1 - yb                                   # NO ask = 1 - YES bid
    k = rule["kind"]
    if k == "band":
        if rule["lo"] <= ya < rule["hi"]:
            return ("yes", ya)
        if rule["lo"] <= na < rule["hi"]:
            return ("no", na)
        return None
    if k == "model":
        p = model_p(w, m)
        if p is None:
            return None
        cy = ya + 0.07 * ya * (1 - ya)
        cn = na + 0.07 * na * (1 - na)
        if p - cy >= rule["edge"]:
            return ("yes", ya)
        if (1 - p) - cn >= rule["edge"]:
            return ("no", na)
        return None
    if k in ("momentum", "reversal"):
        if w["prev_up"] is None:
            return None
        up = w["prev_up"] if k == "momentum" else not w["prev_up"]
        return ("yes", ya) if up else ("no", na)
    if k in ("follow", "fade"):
        if not s or not w["sig1"]:
            return None
        z = math.log(s / w["target"]) / (w["sig1"] * math.sqrt(15))
        if abs(z) < rule["k"] * 0.25:            # k quarter-window typical moves away from the target
            return None
        over = z > 0
        if k == "fade":
            over = not over
        side, px = ("yes", ya) if over else ("no", na)
        if k == "follow" and px >= 0.97 or k == "fade" and px <= 0.03:
            return None
        return (side, px)
    if k == "yes":
        return ("yes", ya)
    if k == "no":
        return ("no", na)
    return None


# ------------------------------------------------------------------ scoring
def boot_lo(xs, n=1000, seed=7):
    if len(xs) < 2:
        return None
    rnd = random.Random(seed)
    means = sorted(sum(rnd.choice(xs) for _ in xs) / len(xs) for _ in range(n))
    return means[int(0.025 * n)]


def run_rule(rule, ws, split, flip=None):
    tr, te = [], []
    for i, w in enumerate(ws):
        d = decide(rule, w)
        if not d:
            continue
        side, px = d
        win = w["up"] if side == "yes" else not w["up"]
        if flip is not None:
            win = flip[i] < px      # "fair price" world: the side bought wins with probability = its price
        p = bet(px, win, with_fee=flip is None)   # the luck check has no fee: a perfectly fair game
        if p is None:
            continue
        (tr if w["open"] < split else te).append(p)
    return tr, te


def summary(xs):
    if not xs:
        return {"n": 0}
    return {"n": len(xs), "profit": round(sum(xs), 2), "per_bet": round(sum(xs) / len(xs), 3),
            "win_rate": round(sum(1 for x in xs if x > 0) / len(xs), 3),
            "roi": round(sum(xs) / (STAKE * len(xs)), 4)}


def calibration(ws, m):
    """How often YES won when Kalshi's mid price said p, at minute m (are Kalshi's prices honest?)."""
    b = defaultdict(lambda: [0, 0, 0.0])
    brier_k = brier_m = n = 0
    for w in ws:
        yb, ya, _, _ = w["m"][m]
        if yb is None or ya is None:
            continue
        mid = (yb + ya) / 2
        k = min(9, int(mid * 10))
        b[k][0] += 1
        b[k][1] += w["up"]
        b[k][2] += mid
        brier_k += (mid - w["up"]) ** 2
        p = model_p(w, m)
        if p is not None:
            brier_m += (p - w["up"]) ** 2
            n += 1
    rows = [{"bucket": f"{k*10}-{k*10+10}c", "n": v[0], "kalshi_said": round(v[2] / v[0], 3),
             "yes_won": round(v[1] / v[0], 3)} for k, v in sorted(b.items()) if v[0]]
    tot = sum(v[0] for v in b.values())
    return {"minute": m, "buckets": rows, "kalshi_brier": round(brier_k / tot, 4) if tot else None,
            "model_brier": round(brier_m / n, 4) if n else None, "n": tot}


def forward():
    """Paper-follow the candidate rules on windows that closed after FORWARD_FROM (fast; hourly)."""
    data = load()
    out = {"made": datetime.now(timezone.utc).isoformat(timespec="seconds"), "from": FORWARD_FROM, "rules": []}
    lines = ["---", "tags: [kalshi, predictions, generated]", "---", "# Kalshi 15-minute forward test", "",
             "*Written by `bot/kalshi15_sim.py --forward` every hour; hand edits are lost.* Paper only: nothing is bet.", "",
             "The rules that passed the [[Kalshi 15-minute simulations (Dec 2026)]], followed on windows that closed after",
             f"{FORWARD_FROM[:10]} (never seen by the simulation). P$10 per bet at Kalshi's real asking price, after Kalshi's fee.",
             "The bar before anything more: 300+ bets, profit after fees, and the cautious end of the range above zero.", "",
             "| Rule | Coin | Bets | Won | Profit | Per bet | Cautious per bet |", "|---|---|---|---|---|---|---|"]
    for r in CANDIDATES:
        for coin, ws in sorted(data.items()):
            xs = []
            for w in ws:
                if w["close"] <= FORWARD_FROM:
                    continue
                d = decide(r, w)
                if d:
                    p = bet(d[1], w["up"] if d[0] == "yes" else not w["up"])
                    if p is not None:
                        xs.append(p)
            sm = summary(xs)
            lo = boot_lo(xs) if len(xs) >= 30 else None
            out["rules"].append({"rule": r["name"], "coin": coin, **sm, "lo95_per_bet": lo})
            lines.append(f"| {r['name']} | {coin} | {sm['n']} | {sm.get('win_rate', 0):.0%} | P${sm.get('profit', 0):+,.2f} | "
                         f"{sm.get('per_bet', 0):+.3f} | {'n/a' if lo is None else f'{lo:+.3f}'} |")
    lines += ["", f"Updated {out['made'][:16].replace('T', ' ')} UTC.", ""]
    FORWARD.parent.mkdir(parents=True, exist_ok=True)
    FORWARD.write_text(json.dumps(out, indent=1), encoding="utf-8")
    FORWARD_NOTE.parent.mkdir(parents=True, exist_ok=True)
    FORWARD_NOTE.write_text("\n".join(lines), encoding="utf-8")
    print(f"Forward test: {sum(x['n'] for x in out['rules'])} paper bets since {FORWARD_FROM[:10]}")
    return 0


def main():
    if "--forward" in sys.argv:
        return forward()
    data = load()
    if not data:
        print("No history yet: run bot/kalshi15_history.py --days 30 first.")
        return 1
    R = rules()
    out = {"made": datetime.now(timezone.utc).isoformat(timespec="seconds"), "rules_tested": len(R) * len(data),
           "stake": STAKE, "coins": {}}
    for coin, ws in data.items():
        add_features(ws)
        days = sorted({w["open"][:10] for w in ws})
        split = days[int(len(days) * TRAIN_FRAC)] if len(days) > 2 else "9999"
        res = []
        for r in R:
            tr, te = run_rule(r, ws, split)
            lo = boot_lo(te) if len(te) >= MIN_TEST else None
            passed = bool(tr and te and sum(tr) > 0 and sum(te) > 0 and len(te) >= MIN_TEST and lo is not None and lo > 0)
            res.append({**{k: v for k, v in r.items() if k != "name"}, "rule": r["name"], "train": summary(tr),
                        "test": summary(te), "test_lo95_per_bet": None if lo is None else round(lo, 3), "passed": passed})
        # luck check: the same rules in a world where Kalshi's prices are exactly fair and there is no fee,
        # so nothing can truly win: whatever passes there passed by luck
        lucky = 0
        for seed in range(LUCK_RUNS):
            rnd = random.Random(11 + seed)
            flips = [rnd.random() for _ in ws]
            for r in R:
                tr, te = run_rule(r, ws, split, flip=flips)
                lo = boot_lo(te, 300) if len(te) >= MIN_TEST else None
                lucky += bool(tr and te and sum(tr) > 0 and sum(te) > 0 and lo is not None and lo > 0)
        lucky = round(lucky / LUCK_RUNS, 1)
        ups = sum(w["up"] for w in ws)
        res.sort(key=lambda x: -(x["test"].get("roi") or -9) if x["test"]["n"] >= MIN_TEST else 9)
        out["coins"][coin] = {
            "windows": len(ws), "first": ws[0]["open"], "last": ws[-1]["close"], "split": split,
            "train_windows": sum(1 for w in ws if w["open"] < split), "test_windows": sum(1 for w in ws if w["open"] >= split),
            "up_share": round(ups / len(ws), 4),
            "repeat_share": round(sum(1 for w in ws if w["prev_up"] is not None and w["prev_up"] == w["up"]) /
                                  max(1, sum(1 for w in ws if w["prev_up"] is not None)), 4),
            "passed": [x for x in res if x["passed"]], "passed_if_fair": lucky,
            "best_test": [x for x in res if x["test"]["n"] >= MIN_TEST][:12],
            "worst_test": [x for x in res if x["test"]["n"] >= MIN_TEST][-5:],
            "families": family_table(res),
            "calibration": [calibration(ws, m) for m in (1, 5, 10, 13)],
            "all": res,
        }
        c = out["coins"][coin]
        print(f"{coin}: {c['windows']} windows {c['first'][:10]}..{c['last'][:10]}, up {c['up_share']:.1%}, "
              f"repeat {c['repeat_share']:.1%}; {len(c['passed'])} rules passed (luck alone: {lucky})")
        for x in c["best_test"][:6]:
            print(f"   {x['rule']}: test {x['test']['n']} bets, ROI {x['test']['roi']:+.1%}, train ROI {x['train'].get('roi', 0):+.1%}")
        for cal in c["calibration"]:
            print(f"   minute {cal['minute']}: Brier Kalshi {cal['kalshi_brier']} vs our model {cal['model_brier']}")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(out, indent=1), encoding="utf-8")
    return 0


def family_table(res):
    fam = defaultdict(lambda: [0, 0.0, 0, 0])
    for x in res:
        t = x["test"]
        if not t["n"]:
            continue
        k = x["kind"]
        fam[k][0] += t["n"]
        fam[k][1] += t["profit"]
        fam[k][2] += 1
        fam[k][3] += t["profit"] > 0
    return {k: {"bets": v[0], "profit": round(v[1], 2), "roi": round(v[1] / (STAKE * v[0]), 4) if v[0] else None,
                "rules": v[2], "rules_in_profit": v[3]} for k, v in fam.items()}


if __name__ == "__main__":
    sys.exit(main())
