"""Hourly PAPER bettors for the rules that passed the prediction-market study (bot/pm_study.py).

No account, no key, no orders: every bet is written down at the price Kalshi was really showing and settled
from Kalshi's own result. Rules come from data/pm/rules.json (written by pm_study.py); each rule says which
category, how many hours before the market is decided, which side and price band, and whether it pays the ask
("taker") or rests an order at the bid ("maker").

A maker bet is first a pending order. It only counts as filled if, in the hour after we "placed" it, Kalshi's
trades went strictly through our price (then our order, even at the back of the queue, would have been filled).
Otherwise it is cancelled and costs nothing. That keeps the bad fills (we mostly get filled when the price moves
against us), which is what the study measured.

Outputs data/pm/paper_bets.csv, data/pm/paper_bets.json (shown on predict.html) and
vault/Predictions/Prediction-market paper bets.md (rewritten every run).
Runs in refresh.yml after kalshi_bets.py. Kalshi only answers from the PC; elsewhere it records the error.
"""
from __future__ import annotations

import csv
import json
import os
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pm_kalshi as K  # noqa: E402  (shares the "hours before it is decided" rule with the study)

ROOT = Path(__file__).resolve().parent.parent
PD = ROOT / "data" / "pm"
RULES = PD / "rules.json"
BETS = PD / "paper_bets.csv"
OUT = PD / "paper_bets.json"
NOTE = ROOT / "vault" / "Predictions" / "Prediction-market paper bets.md"
STAKE = 10.0
MAX_SPREAD = 0.10
SLACK = 0.5            # hours: a "24h before" rule bets on markets 23.5-24.5 hours from being decided
MAX_SERIES = 12        # series per category looked at each hour
COLS = ["placed_utc", "rule", "mode", "series", "category", "ticker", "title", "side", "price", "contracts", "fee",
        "cost", "mid", "hours_left", "end_utc", "status", "result", "payout", "profit", "settled_utc"]


def fmt(t):
    return t.strftime("%Y-%m-%d %H:%M")


def parse(s):
    return datetime.strptime(s, "%Y-%m-%d %H:%M").replace(tzinfo=timezone.utc)


def fee(rate, n, price):
    import math
    return math.ceil(round(rate * n * price * (1 - price) * 100, 6)) / 100


def read_bets():
    if not BETS.exists():
        return []
    with open(BETS, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def write_bets(rows):
    PD.mkdir(parents=True, exist_ok=True)
    with open(BETS, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLS)
        w.writeheader()
        w.writerows(rows)


def load_rules():
    try:
        j = json.loads(RULES.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return [], {}
    return [r for r in j.get("rules", []) if r.get("venue") == "kalshi"], j.get("series", {})


def series_meta():
    meta = {}
    p = K.D / "series.csv"
    if p.exists():
        with open(p, encoding="utf-8", newline="") as f:
            for r in csv.DictReader(f):
                meta[r["ticker"]] = r
    return meta


def rates(meta, st):
    m = meta.get(st, {})
    try:
        fm = float(m.get("fee_mult") or 1)
    except ValueError:
        fm = 1.0
    tk = fm if fm <= 0.2 else 0.07 * fm
    return tk, (tk / 4 if "maker" in (m.get("fee_type") or "") else 0.0)


def open_markets(st):
    out, cursor = [], ""
    for _ in range(5):
        p = dict(series_ticker=st, status="open", limit=1000, mve_filter="exclude")
        if cursor:
            p["cursor"] = cursor
        j = K.get("/markets", **p)
        out += j.get("markets") or []
        cursor = j.get("cursor") or ""
        if not cursor:
            break
    return out


def matches(rule, h, mid_yes):
    """Which side this rule buys (yes/no) for a market h hours from being decided with YES mid `mid_yes`."""
    a, b = rule["hmin"], rule["hmax"]
    if not (a - SLACK <= h <= b + SLACK):
        return None
    for side in (("yes", "no") if rule["side"] == "any" else (rule["side"],)):
        m = mid_yes if side == "yes" else 1 - mid_yes
        if rule["lo"] <= m < rule["hi"]:
            return side
    return None


def place(now, bets, rules, series_by_cat, meta, status):
    have = {(b["rule"], b["ticker"]) for b in bets}
    cats = {r["cat"] for r in rules}
    want = []
    for c in cats:
        want += series_by_cat.get(c, [])[:MAX_SERIES] if c != "all" else \
            [s for v in series_by_cat.values() for s in v[:4]]
    added = 0
    for st in dict.fromkeys(want):
        try:
            ms = open_markets(st)
        except Exception as e:      # noqa: BLE001
            status["error"] = f"{st}: {e}"
            continue
        cat = next((c for c, v in series_by_cat.items() if st in v), "other")
        tk, mk = rates(meta, st)
        for m in ms:
            status["markets_seen"] += 1
            end = K.end_of(m)
            close = K.ts(m.get("close_time"))
            if not end or (close and close <= now):
                continue
            h = (end - now).total_seconds() / 3600
            bid, ask = K.dollars(m, "yes_bid"), K.dollars(m, "yes_ask")
            if bid is None or ask is None or not (0.005 < bid < ask < 0.995) or ask - bid > MAX_SPREAD:
                continue
            mid = (bid + ask) / 2
            for r in rules:
                if r["cat"] not in ("all", cat) or (r["name"], m["ticker"]) in have:
                    continue
                side = matches(r, h, mid)
                if not side:
                    continue
                if r["mode"] == "taker":
                    px = ask if side == "yes" else round(1 - bid, 4)
                    rate, st_ = tk, "filled"
                else:
                    px = bid if side == "yes" else round(1 - ask, 4)
                    rate, st_ = mk, "pending"
                n = int(STAKE // px)
                if n < 1:
                    continue
                f = fee(rate, n, px)
                bets.append(dict(placed_utc=fmt(now), rule=r["name"], mode=r["mode"], series=st, category=cat,
                                 ticker=m["ticker"], title=(m.get("title") or "")[:90] + (
                                     f" — {m.get('yes_sub_title')}" if m.get("yes_sub_title") else ""),
                                 side=side, price=px, contracts=n, fee=f, cost=round(n * px + f, 2), mid=round(mid, 4),
                                 hours_left=round(h, 1), end_utc=fmt(close or end), status=st_, result="", payout="",
                                 profit="", settled_utc=""))
                have.add((r["name"], m["ticker"]))
                added += 1
    return added


def fill_makers(now, bets, status):
    """Pending resting orders: filled if trades went through our price within an hour of placing, else cancelled."""
    n = 0
    for b in bets:
        if b["status"] != "pending":
            continue
        t0 = parse(b["placed_utc"])
        if now < t0 + timedelta(minutes=65):
            continue
        try:
            cs = K.candles_market(b["series"], b["ticker"], t0, t0 + timedelta(hours=1, minutes=5), False)
        except Exception as e:      # noqa: BLE001
            status["error"] = f"fill {b['ticker']}: {e}"
            continue
        px = float(b["price"])
        if b["side"] == "yes":
            hit = any(c[4] is not None and c[6] > 0 and c[4] < px - 1e-9 for c in cs)
        else:   # our NO bid at px = selling YES at 1 - px: filled if YES traded above that
            hit = any(c[5] is not None and c[6] > 0 and c[5] > 1 - px + 1e-9 for c in cs)
        b["status"] = "filled" if hit else "cancelled"
        if not hit:
            b.update(cost=0, profit=0)
        n += 1
    return n


def settle(now, bets, status):
    due = sorted({b["ticker"] for b in bets if b["status"] == "filled" and not b["result"]
                  and parse(b["end_utc"]) < now - timedelta(minutes=10)})
    got = {}
    for i in range(0, len(due), 50):
        try:
            for m in K.get("/markets", tickers=",".join(due[i:i + 50]), limit=1000).get("markets", []):
                got[m["ticker"]] = m
        except Exception as e:      # noqa: BLE001
            status["error"] = f"settle: {e}"
    for t in due:
        if t not in got:
            try:
                got[t] = K.get(f"/historical/markets/{t}").get("market", {})
            except Exception:       # noqa: BLE001
                pass
    n = 0
    for b in bets:
        m = got.get(b["ticker"])
        if b["status"] != "filled" or b["result"] or not m:
            continue
        res = m.get("result")
        if res in ("yes", "no"):
            payout = float(b["contracts"]) if res == b["side"] else 0.0
        elif m.get("status") in ("finalized", "settled"):
            res, payout = "void", float(b["cost"])
        else:
            continue
        b.update(result=res, payout=round(payout, 2), profit=round(payout - float(b["cost"]), 2),
                 settled_utc=fmt(now))
        n += 1
    return n


# ------------------------------------------------------------------ Polymarket check (real asks)
GAMMA = "https://gamma-api.polymarket.com"
CLOB = "https://clob.polymarket.com"
POLY_RULE = dict(name="poly-sports-second-outcome-50-70-2-3d", venue="poly", cat="sports", mode="taker", side="o1",
                 lo=0.50, hi=0.70, hmin=48, hmax=72, strict=False,
                 label="Polymarket sports: buy the second outcome (e.g. the home team or Under) when its real ask is "
                       "50-70¢, 2-3 days before (checks the study's best Polymarket result at real prices)")
POLY_FEE_SPORTS = 0.05


def _pget(url, **params):
    import requests
    r = requests.get(url, params=params, timeout=30, headers=K.UA)
    r.raise_for_status()
    return r.json()


def _jl(x):
    if isinstance(x, list):
        return x
    try:
        return json.loads(x or "[]")
    except (TypeError, ValueError):
        return []


def poly_place(now, bets, status):
    """The study's Polymarket history is one price per hour, not a tradable ask, so its best Polymarket result
    can't be trusted yet. This bettor writes down the REAL best ask from Polymarket's order book instead."""
    have = {(b["rule"], b["ticker"]) for b in bets}
    lo, hi = now + timedelta(hours=POLY_RULE["hmin"] - SLACK), now + timedelta(hours=POLY_RULE["hmax"] + SLACK)
    evs = _pget(f"{GAMMA}/events", tag_slug="sports", active="true", closed="false", limit=200,
                end_date_min=lo.strftime("%Y-%m-%dT%H:%M:%SZ"), end_date_max=hi.strftime("%Y-%m-%dT%H:%M:%SZ"))
    added = 0
    for ev in evs if isinstance(evs, list) else []:
        for m in ev.get("markets") or []:
            end = K.ts(m.get("endDate") or ev.get("endDate"))
            outs, toks = _jl(m.get("outcomes")), _jl(m.get("clobTokenIds"))
            if not end or len(outs) != 2 or len(toks) != 2 or m.get("closed"):
                continue
            h = (end - now).total_seconds() / 3600
            if not (POLY_RULE["hmin"] - SLACK <= h <= POLY_RULE["hmax"] + SLACK):
                continue
            mid_key = f"poly:{m.get('id')}"
            if (POLY_RULE["name"], mid_key) in have:
                continue
            status["markets_seen"] += 1
            for k, tok in enumerate(toks):
                if POLY_RULE["side"] != "any" and f"o{k}" != POLY_RULE["side"]:
                    continue
                try:
                    book = _pget(f"{CLOB}/book", token_id=tok)
                except Exception:       # noqa: BLE001
                    continue
                asks = [(float(a["price"]), float(a["size"])) for a in book.get("asks") or []]
                bids = [float(b["price"]) for b in book.get("bids") or []]
                if not asks or not bids:
                    continue
                ask, size = min(asks)
                bid = max(bids)
                if not (POLY_RULE["lo"] <= ask < POLY_RULE["hi"]) or ask - bid > MAX_SPREAD:
                    continue
                n = int(STAKE // ask)
                if n < 1 or size < n:
                    continue
                f = round(POLY_FEE_SPORTS * n * ask * (1 - ask), 4)
                bets.append(dict(placed_utc=fmt(now), rule=POLY_RULE["name"], mode="taker", series=ev.get("slug", "")[:40],
                                 category="sports", ticker=mid_key, title=f"{(m.get('question') or '')[:80]} — {outs[k]}",
                                 side=f"o{k}", price=ask, contracts=n, fee=f, cost=round(n * ask + f, 2),
                                 mid=round((ask + bid) / 2, 4), hours_left=round(h, 1), end_utc=fmt(end), status="filled",
                                 result="", payout="", profit="", settled_utc=""))
                have.add((POLY_RULE["name"], mid_key))
                added += 1
                break           # one side per market
    return added


def poly_settle(now, bets, status):
    n = 0
    for b in bets:
        if b["rule"] != POLY_RULE["name"] or b["result"] or b["status"] != "filled":
            continue
        if parse(b["end_utc"]) > now - timedelta(hours=3):
            continue
        try:
            m = _pget(f"{GAMMA}/markets/{b['ticker'].split(':', 1)[1]}")
        except Exception as e:      # noqa: BLE001
            status["error"] = f"poly settle: {e}"
            continue
        prices = _jl(m.get("outcomePrices"))
        if not m.get("closed") or len(prices) != 2:
            continue
        k = int(b["side"][1])
        try:
            won = float(prices[k]) > 0.98
            lost = float(prices[k]) < 0.02
        except ValueError:
            continue
        if not (won or lost):
            res, payout = "void", float(b["cost"])
        else:
            res, payout = ("win" if won else "loss"), (float(b["contracts"]) if won else 0.0)
        b.update(result=res, payout=round(payout, 2), profit=round(payout - float(b["cost"]), 2), settled_utc=fmt(now))
        n += 1
    return n


def score(bets, rules):
    out = {}
    for r in rules:
        rs = [b for b in bets if b["rule"] == r["name"]]
        done = [b for b in rs if b["result"] in ("yes", "no", "win", "loss")]
        staked = sum(float(b["cost"]) for b in done)
        profit = sum(float(b["profit"]) for b in done)
        out[r["name"]] = dict(label=r.get("label", r["name"]), mode=r["mode"], strict=r.get("strict", False),
                              study_test_ret=r.get("test_ret"), bets=len([b for b in rs if b["status"] != "cancelled"]),
                              pending=len([b for b in rs if b["status"] == "pending"]),
                              cancelled=len([b for b in rs if b["status"] == "cancelled"]),
                              settled=len(done), won=sum(b["result"] in (b["side"], "win") for b in done),
                              staked=round(staked, 2), profit=round(profit, 2),
                              roi=round(profit / staked, 4) if staked else None)
    return out


def write_note(state):
    L = ["---", "type: forecast", f"updated: {state['updated_utc']}", "tags: [kalshi, paper, prediction-markets]", "---",
         "# Prediction-market paper bets", "",
         "*Rewritten every hour by `bot/pm_bets.py`: hand edits here are lost.*", "",
         "Paper bets at Kalshi's real prices in every category, following the rules that passed the "
         "[[Prediction markets study (Dec 2026)]]. No account, no money, no orders. Bets are P$10 each, a winning "
         "contract pays $1, fees are Kalshi's. \"Resting\" bets only count if Kalshi's trades went through our price "
         "within the hour; otherwise they are cancelled.", ""]
    s = state["status"]
    L.append(f"- Last run {state['updated_utc'][:16]} UTC on {s.get('runner', '?')}: looked at {s['markets_seen']} "
             f"markets, placed {s['placed']}, fills checked {s['fills']}, settled {s['settled']}"
             + (f". Error: {s['error'][:100]}" if s.get("error") else "."))
    L += ["", "| Rule | How | Bets | Settled | Won | Staked | Profit | Return | In the study |", "|---|---|---|---|---|---|---|---|---|"]
    for name, o in state["rules"].items():
        roi = "–" if o["roi"] is None else f"{o['roi'] * 100:+.1f}%"
        st = "–" if o["study_test_ret"] is None else f"{o['study_test_ret'] * 100:+.1f}%"
        L.append(f"| {o['label']} | {o['mode']} | {o['bets']} | {o['settled']} | {o['won']} | ${o['staked']:,.2f} | "
                 f"${o['profit']:,.2f} | {roi} | {st} |")
    if not state["rules"]:
        L.append("| (no rule passed the study) | | | | | | | | |")
    L += ["", "The bar before anything beyond paper: 300+ settled bets over 30+ days, still profitable after fees, "
          "and Mikey's yes. Bets on favourites win small and often and lose big and rarely, so a good-looking month "
          "can be wiped out by one bad week.", "",
          "See also: [[Prediction markets study (Dec 2026)]] · [[Kalshi paper bets]] · [[Prediction market]] · [[Home]]", ""]
    NOTE.parent.mkdir(parents=True, exist_ok=True)
    NOTE.write_text("\n".join(L), encoding="utf-8")


def run(now=None):
    now = now or datetime.now(timezone.utc)
    rules, series_by_cat = load_rules()
    bets = read_bets()
    status = dict(runner=os.environ.get("RUNNER_NAME", "local"), markets_seen=0, placed=0, fills=0, settled=0,
                  error=None)
    if rules:
        try:
            status["fills"] = fill_makers(now, bets, status)
            status["settled"] = settle(now, bets, status)
            status["placed"] = place(now, bets, rules, series_by_cat, series_meta(), status)
        except Exception as e:      # noqa: BLE001
            status["error"] = str(e)[:200]
    try:        # Polymarket check at real asks (always on; paper only)
        status["settled"] += poly_settle(now, bets, status)
        status["placed"] += poly_place(now, bets, status)
    except Exception as e:      # noqa: BLE001
        status["error"] = (status["error"] or "") + f" poly: {str(e)[:120]}"
    rules = rules + [POLY_RULE]
    if bets or BETS.exists():
        write_bets(bets)
    recent = sorted(bets, key=lambda b: b["placed_utc"], reverse=True)[:150]
    state = dict(updated_utc=now.strftime("%Y-%m-%dT%H:%M:%S+00:00"), status=status, rules=score(bets, rules),
                 recent=recent, bar=dict(settled=300, days=30))
    PD.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(state, indent=1), encoding="utf-8")
    write_note(state)
    print(f"pm bets: {len(rules)} rules, saw {status['markets_seen']} markets, placed {status['placed']}, "
          f"fills {status['fills']}, settled {status['settled']}" + (f", error: {status['error']}" if status["error"] else ""))
    return state


if __name__ == "__main__":
    run()
