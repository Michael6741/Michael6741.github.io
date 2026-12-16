"""The 15-minute Kalshi bot's memory and learning loop. PAPER ONLY: nothing is ever bet.

Every hour (step in refresh.yml):
1. Replays every window that settled since each active rule started and writes down what the bot picked and
   how it turned out: data/kalshi/picks15.csv (one row per pick). This is the bot's memory of its predictions.
   A rule only ever picks in windows that came AFTER it was switched on, so this is a true forward test.
2. Retires rules that are losing: after 100 picks with a loss after fees, or after 300 picks if the cautious
   end of the 95% range is still below zero. A rule that reaches 300 picks with profit and a cautious range above
   zero is flagged "cleared the bar"; anything beyond paper still needs Mikey's yes.

Once a week (when the last re-test is 7+ days old, or with --force):
3. Re-runs the full simulation (bot/kalshi15_sim.py: 344 rules, train/test split, fees, luck check) on all the
   history so far, PLUS new "neighbour" rules around each active rule (a minute earlier/later, price bands
   shifted by 2c), so the rule list grows where things look promising.
4. Switches on at most 2 new rules per coin per week, and none in a week where no more rules passed than pass
   by luck alone (the luck check). Only price-band rules (the kind the website's pick box can
   show) that passed every test, best cautious result first. A retired rule can come back only after 4 weeks.
   With ~344 rules a couple pass by luck alone every week, so a new rule is "on trial": step 2 retires it if
   the new windows don't confirm it.

Everything it decides is logged with a date and a reason:
  data/kalshi/rules15.json                      active and retired rules, their scores, every change, weekly findings
  data/kalshi/picks15.csv                       every paper pick and its result
  vault/Predictions/Kalshi 15-minute learning log.md   the same, readable (code-written)
The website's "Bot's pick" box reads the active rules from rules15.json.
"""
from __future__ import annotations

import csv
import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kalshi15_sim as S  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
RULES = ROOT / "data" / "kalshi" / "rules15.json"
PICKS = ROOT / "data" / "kalshi" / "picks15.csv"
NOTE = ROOT / "vault" / "Predictions" / "Kalshi 15-minute learning log.md"
PICK_COLS = ["window_open", "coin", "rule", "minute", "side", "price", "result", "won", "profit"]
RETIRE_LOSS_N = 100
BAR_N = 300
MAX_NEW_PER_COIN = 2
MAX_ACTIVE_PER_COIN = 6
COMEBACK_DAYS = 28


def rid(r):
    return f"band:m{r['m']}:{round(r['lo'] * 100, 1):g}-{round(r['hi'] * 100, 1):g}"


def band_name(r):
    return f"Buy the side priced {round(r['lo'] * 100, 1):g}-{round(r['hi'] * 100, 1):g}c after {r['m']} minutes"


def now_iso():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def seed():
    """The starting rules: the ones that passed the first simulation (2026-12-15)."""
    since, why = "2026-12-16T00:00:00Z", "passed the first simulation (2026-12-15); on trial"
    start = [(12, 0.92, 0.97, ("BTC", "ETH")), (11, 0.97, 0.995, ("BTC", "ETH")), (11, 0.25, 0.40, ("BTC",))]
    rules, log = [], []
    for m, lo, hi, coins in start:
        for c in coins:
            r = {"kind": "band", "m": m, "lo": lo, "hi": hi, "coin": c}
            r.update(id=rid(r), name=band_name(r), status="active", since=since, until=None, why=why)
            rules.append(r)
            log.append({"date": since[:10], "coin": c, "rule": r["name"], "change": "switched on", "why": why})
    return {"rules": rules, "log": log, "weeks": [], "last_weekly": "2026-12-15T22:00:00Z"}


def load_state():
    if RULES.exists():
        return json.loads(RULES.read_text(encoding="utf-8"))
    return seed()


# ------------------------------------------------------------------ 1-2: memory and retirement (hourly)
def replay(state, data):
    picks = []
    for r in state["rules"]:
        ws = data.get(r["coin"], [])
        for w in ws:
            if w["open"] < r["since"] or (r.get("until") and w["open"] >= r["until"]):
                continue
            d = S.decide(r, w)
            if not d:
                continue
            side, px = d
            won = w["up"] if side == "yes" else not w["up"]
            p = S.bet(px, won)
            if p is None:
                continue
            picks.append({"window_open": w["open"], "coin": r["coin"], "rule": r["id"], "minute": r["m"], "side": side,
                          "price": px, "result": "up" if w["up"] else "down", "won": int(won), "profit": round(p, 2)})
    picks.sort(key=lambda p: (p["window_open"], p["coin"], p["rule"]))
    return picks


def score(state, picks):
    today = now_iso()
    for r in state["rules"]:
        xs = [p["profit"] for p in picks if p["rule"] == r["id"] and p["coin"] == r["coin"]]
        lo = S.boot_lo(xs) if len(xs) >= 30 else None
        r["score"] = {**S.summary(xs), "lo95_per_bet": None if lo is None else round(lo, 3)}
        if r["status"] != "active":
            continue
        n, prof = len(xs), sum(xs)
        why = None
        if n >= RETIRE_LOSS_N and prof < 0:
            why = f"losing after {n} picks (P${prof:+.2f} after fees)"
        elif n >= BAR_N and (lo is None or lo <= 0):
            why = f"no clear edge after {n} picks (cautious result {lo:+.3f} per bet)"
        if why:
            r.update(status="retired", until=today, why=why)
            state["log"].append({"date": today[:10], "coin": r["coin"], "rule": r["name"], "change": "retired", "why": why})
        elif n >= BAR_N and prof > 0 and lo and lo > 0 and not r.get("cleared"):
            r["cleared"] = today[:10]
            state["log"].append({"date": today[:10], "coin": r["coin"], "rule": r["name"], "change": "cleared the bar",
                                 "why": f"{n} picks, P${prof:+.2f}, cautious {lo:+.3f}/bet. Paper only until Mikey decides."})


# ------------------------------------------------------------------ 3-4: weekly re-test and new rules
def neighbours(state):
    out, seen = [], set()
    for r in state["rules"]:
        if r["status"] != "active":
            continue
        for dm in (-1, 0, 1):
            for dlo, dhi in ((-0.02, 0), (0.02, 0), (0, -0.02), (0, 0.02), (-0.02, -0.02), (0.02, 0.02)):
                m, lo, hi = r["m"] + dm, round(r["lo"] + dlo, 3), round(min(0.995, r["hi"] + dhi), 3)
                if not (1 <= m <= 14 and 0.01 <= lo < hi <= 0.995):
                    continue
                n = {"kind": "band", "m": m, "lo": lo, "hi": hi}
                if rid(n) in seen:
                    continue
                seen.add(rid(n))
                n["name"] = f"Buy the side priced {round(lo * 100, 1):g}-{round(hi * 100, 1):g}c at minute {m}"
                out.append(n)
    return out


def weekly(state):
    base = S.rules
    extra = neighbours(state)
    S.rules = lambda: base() + [x for x in extra if rid(x) not in {rid(y) for y in base() if y["kind"] == "band"}]
    S.main()
    S.rules = base
    res = json.loads(S.OUT.read_text(encoding="utf-8"))
    today = now_iso()
    week = {"date": today[:10], "rules_tested": res["rules_tested"], "coins": {}}
    for coin, c in res["coins"].items():
        week["coins"][coin] = {"windows": c["windows"], "passed": len(c["passed"]), "passed_by_luck": c["passed_if_fair"],
                               "brier_kalshi_m13": c["calibration"][-1]["kalshi_brier"],
                               "brier_model_m13": c["calibration"][-1]["model_brier"],
                               "best": [{"rule": x["rule"], "test_roi": x["test"].get("roi"), "test_n": x["test"]["n"]}
                                        for x in c["best_test"][:3]]}
        active = [r for r in state["rules"] if r["coin"] == coin and r["status"] == "active"]
        known = {r["id"]: r for r in state["rules"] if r["coin"] == coin}
        cands = sorted((x for x in c["passed"] if x["kind"] == "band"), key=lambda x: -(x["test_lo95_per_bet"] or 0))
        added = 0
        if len(c["passed"]) <= c["passed_if_fair"]:
            cands = []          # no more passes than luck alone would give: switch nothing on this week
            state["log"].append({"date": today[:10], "coin": coin, "rule": "(none)", "change": "nothing switched on",
                                 "why": f"{len(c['passed'])} rules passed, no more than the {c['passed_if_fair']} that pass by luck alone"})
        for x in cands:
            if added >= MAX_NEW_PER_COIN or len(active) + added >= MAX_ACTIVE_PER_COIN:
                break
            r = {"kind": "band", "m": x["m"], "lo": x["lo"], "hi": x["hi"], "coin": coin}
            r["id"], r["name"] = rid(r), band_name(r)
            if any(a["m"] == r["m"] and a["lo"] < r["hi"] and r["lo"] < a["hi"] for a in active):
                continue        # overlaps a rule already on: a near-copy adds no new evidence
            old = known.get(r["id"])
            if old and (old["status"] == "active" or
                        (old.get("until") and datetime.fromisoformat(old["until"].replace("Z", "+00:00")) >
                         datetime.now(timezone.utc) - timedelta(days=COMEBACK_DAYS))):
                continue
            why = (f"passed the {today[:10]} re-test: test {x['test']['n']} bets, ROI {x['test']['roi']:+.1%}, "
                   f"cautious {x['test_lo95_per_bet']:+.3f}/bet; {c['passed_if_fair']} rules pass by luck alone, so on trial")
            if old:
                state["rules"].remove(old)
            r.update(status="active", since=today, until=None, why=why)
            state["rules"].append(r)
            state["log"].append({"date": today[:10], "coin": coin, "rule": r["name"], "change": "switched on", "why": why})
            added += 1
            active.append(r)
        week["coins"][coin]["switched_on"] = added
    state["weeks"].append(week)
    state["last_weekly"] = today


# ------------------------------------------------------------------ output
def write(state, picks):
    state["updated"] = now_iso()
    RULES.parent.mkdir(parents=True, exist_ok=True)
    RULES.write_text(json.dumps(state, indent=1), encoding="utf-8")
    with open(PICKS, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=PICK_COLS)
        w.writeheader()
        w.writerows(picks)
    L = ["---", "tags: [kalshi, predictions, generated]", "---", "# Kalshi 15-minute learning log", "",
         "*Written by `bot/kalshi15_learn.py` every hour; hand edits are lost.* Paper only: nothing is ever bet.", "",
         "How the 15-minute bot learns: every hour it records each pick its active rules made on new windows and how "
         "they turned out; it retires rules that lose; once a week it re-runs the "
         "[[Kalshi 15-minute simulations (Dec 2026)|simulation]] on all history so far, tries new rules next to the "
         "active ones, and switches on (at most 2 per coin) the ones that pass. New rules are on trial: a couple pass "
         "by luck every week.", "",
         f"Bar for anything beyond paper: {BAR_N}+ picks, profit after fees, cautious range above zero, then Mikey decides.", "",
         "## Rules now", "", "| Coin | Rule | Status | Since | Picks | Won | Profit | Cautious/bet |", "|---|---|---|---|---|---|---|---|"]
    for r in sorted(state["rules"], key=lambda r: (r["status"] != "active", r["coin"], r["m"])):
        sc = r.get("score") or {"n": 0}
        L.append(f"| {r['coin']} | {r['name']} | {r['status']}{' ✅ cleared the bar' if r.get('cleared') else ''} | {r['since'][:10]} | "
                 f"{sc['n']} | {sc.get('win_rate', 0):.0%} | P${sc.get('profit', 0):+,.2f} | "
                 f"{'n/a' if sc.get('lo95_per_bet') is None else format(sc['lo95_per_bet'], '+.3f')} |")
    L += ["", "## Last 20 picks", "", "| Window (UTC) | Coin | Rule | Pick | Price | Result | Profit |", "|---|---|---|---|---|---|---|"]
    for p in picks[-20:][::-1]:
        L.append(f"| {p['window_open'][5:16].replace('T', ' ')} | {p['coin']} | {p['rule']} | {p['side'].upper()} | "
                 f"{round(p['price'] * 100)}c | {p['result']} {'✓' if p['won'] else '✗'} | P${p['profit']:+.2f} |")
    if not picks:
        L.append("| (no picks yet) | | | | | | |")
    L += ["", "## Changes", ""] + [f"- {x['date']} · {x['coin']} · **{x['change']}**: {x['rule']} ({x['why']})"
                                   for x in state["log"][::-1]]
    L += ["", "## Weekly re-tests", ""]
    for wk in state["weeks"][::-1]:
        for coin, c in wk["coins"].items():
            best = "; ".join(f"{b['rule']} ({b['test_roi']:+.1%}, {b['test_n']} bets)" for b in c["best"])
            L.append(f"- {wk['date']} · {coin}: {c['windows']} windows, {c['passed']} of {wk['rules_tested'] // len(wk['coins'])} "
                     f"rules passed (luck alone: {c['passed_by_luck']}), {c['switched_on']} switched on. Brier at minute 13: "
                     f"Kalshi {c['brier_kalshi_m13']} vs our model {c['brier_model_m13']}. Best in test: {best}")
    if not state["weeks"]:
        L.append("- First weekly re-test due a week after 2026-12-15.")
    L += ["", f"Updated {state['updated'][:16].replace('T', ' ')} UTC. Data: `data/kalshi/rules15.json`, `data/kalshi/picks15.csv`.", ""]
    NOTE.parent.mkdir(parents=True, exist_ok=True)
    NOTE.write_text("\n".join(L), encoding="utf-8")


def main():
    state = load_state()
    data = S.load()
    if not data:
        print("No 15-minute history yet.")
        return 0
    for ws in data.values():
        S.add_features(ws)
    due = datetime.now(timezone.utc) - datetime.fromisoformat(state["last_weekly"].replace("Z", "+00:00")) >= timedelta(days=7)
    if "--force" in sys.argv or ("--weekly" in sys.argv and due):
        weekly(state)
        data = S.load()
        for ws in data.values():
            S.add_features(ws)
    picks = replay(state, data)
    score(state, picks)
    write(state, picks)
    act = sum(r["status"] == "active" for r in state["rules"])
    print(f"15-minute learning: {act} active rules, {len(picks)} paper picks on record.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
