"""Prediction-market study: are Kalshi and Polymarket prices right, and does any simple betting rule make
money after fees on markets it was NOT picked on?

Reads data/pm/kalshi/ (bot/pm_kalshi.py) and data/pm/poly/ (bot/pm_poly.py). Writes results/pm_study.json
and results/pm_study.md. Paper research only: nothing here trades.

How a rule is tested (honest version):
- Every market is a bet of $10 at one moment: h hours before it is decided, using only prices known then.
- Kalshi "taker" bets pay the real ask (YES) or 1 - bid (NO) plus Kalshi's fee for that series.
  Kalshi "maker" bets rest at the bid; they count only if a trade went strictly through our price in the
  next hour (so we also get the bad fills that make market making hard), and pay the maker fee if the series has one.
- Polymarket's history is a single price, so a taker pays that price + 1 cent (half a typical spread) + the
  November 2026 taker fee for its category (rates applied to all history, which is cautious).
- Markets are split by date: the older 65% picks rules ("train"), the newest 35% checks them ("test").
- A rule passes only if, on BOTH the train and the test markets, it made money with a 95% confidence band above
  zero (bootstrap over whole days, since markets decided the same day move together), still made money with fees
  doubled, and had 150+ test bets on 30+ different days. Only Kalshi rules can pass (real bid/ask); Polymarket
  rules that would pass are listed for a live check at real asks.
- We count how many rules were tried and how many would pass by luck alone.

Usage: python bot/pm_study.py
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
KD, PD = ROOT / "data" / "pm" / "kalshi", ROOT / "data" / "pm" / "poly"
OUT_J, OUT_M = ROOT / "results" / "pm_study.json", ROOT / "results" / "pm_study.md"
STAKE = 10.0
SPLIT = 0.65
MAX_SPREAD = 0.10
POLY_HALF_SPREAD = 0.01
BOOT = 1000
RNG = np.random.default_rng(7)
BANDS = [(0.01, 0.05), (0.05, 0.15), (0.15, 0.30), (0.30, 0.50), (0.50, 0.70), (0.70, 0.85), (0.85, 0.95),
         (0.95, 0.99)]
HB = {"1h": (1, 1), "2-3h": (2, 3), "6-12h": (6, 12), "1d": (24, 24), "2-3d": (48, 72), "1w": (168, 168)}

RULES_OUT = ROOT / "data" / "pm" / "rules.json"
MAX_PAPER = 10       # paper bettors made from passed rules (best lower bound first)
POLY_FEE = {"sports": 0.05, "politics": 0.05, "finance": 0.05, "tech": 0.05, "other": 0.05, "crypto": 0.01,
            "economics": 0.01, "culture": 0.01, "weather": 0.01, "geopolitics": 0.0}


# ---------- loading ----------
def kalshi_cat(c):
    c = (c or "").lower()
    for key, name in (("sport", "sports"), ("elect", "politics"), ("polit", "politics"), ("econ", "economics"),
                      ("financ", "finance"), ("commodit", "commodities"), ("weather", "weather"), ("climate", "weather"), ("crypto", "crypto"),
                      ("entertain", "culture"), ("mention", "culture"), ("social", "culture"), ("tech", "tech"),
                      ("science", "tech"), ("compan", "finance"), ("world", "geopolitics")):
        if key in c:
            return name
    return "other"


def poly_cat(tags):
    t = (tags or "").lower()
    for keys, name in ((("nba", "nfl", "nhl", "mlb", "sports", "soccer", "ncaa", "tennis", "ufc", "f1", "golf",
                         "esports"), "sports"),
                       (("geopolitics", "ukraine", "israel", "iran", "china", "middle-east"), "geopolitics"),
                       (("election", "politics", "trump", "congress", "senate"), "politics"),
                       (("fed", "economy", "inflation", "cpi", "jobs", "rates", "macro"), "economics"),
                       (("crypto", "bitcoin", "ethereum", "solana"), "crypto"),
                       (("weather", "climate", "temperature", "hurricane"), "weather"),
                       (("stocks", "finance", "business", "earnings", "ipo"), "finance"),
                       (("tech", "ai", "openai", "science"), "tech"),
                       (("culture", "pop-culture", "movies", "music", "awards", "tv", "mentions"), "culture")):
        if any(k in t.split("|") or k in t for k in keys):
            return name
    return "other"


def load_kalshi():
    if not (KD / "markets.csv.gz").exists():
        return pd.DataFrame()
    m = pd.read_csv(KD / "markets.csv.gz", dtype=str).drop_duplicates("ticker").rename(columns={"last": "last_mkt"})
    s = pd.read_csv(KD / "snaps.csv.gz", dtype={"ticker": str}).drop_duplicates(["ticker", "h"])
    df = s.merge(m, on="ticker", how="inner")
    df["venue"] = "kalshi"
    df["cat"] = df["category"].map(kalshi_cat)
    df["y"] = (df["result"] == "yes").astype(float)
    df["end"] = pd.to_datetime(df["exp_utc"], utc=True, errors="coerce")
    for c in ("bid", "ask", "last", "next_lo", "next_hi", "vol"):
        df[c] = pd.to_numeric(df[c], errors="coerce")
    fm = pd.to_numeric(df["fee_mult"], errors="coerce")
    # Kalshi's fee_multiplier scales the standard 0.07 taker rate (1 = standard, 0.5 = half, 0 = free)
    df["tk_rate"] = np.where(fm.isna(), 0.07, np.where(fm <= 0.2, fm, 0.07 * fm))
    df["mk_rate"] = np.where(df["fee_type"].fillna("").str.contains("maker"), df["tk_rate"] / 4, 0.0)
    # a usable quote: both sides present, not crossed, spread not too wide
    ok = df["bid"].between(0.005, 0.995) & df["ask"].between(0.005, 0.995) & (df["ask"] > df["bid"]) & \
        ((df["ask"] - df["bid"]) <= MAX_SPREAD)
    df = df[ok].copy()
    df["mid"] = (df["bid"] + df["ask"]) / 2
    return df


def load_poly():
    if not (PD / "markets3.csv.gz").exists():
        return pd.DataFrame()
    m = pd.read_csv(PD / "markets3.csv.gz", dtype=str).drop_duplicates("market")
    s = pd.read_csv(PD / "snaps3.csv.gz", dtype={"market": str}).drop_duplicates(["market", "h"])
    df = s.merge(m, on="market", how="inner")
    df["venue"] = "poly"
    df["cat"] = df["tags"].map(poly_cat)
    df["y"] = (df["result"] == "yes").astype(float)
    df["end"] = pd.to_datetime(df["end_utc"], utc=True, errors="coerce")
    df["p"] = pd.to_numeric(df["p"], errors="coerce")
    df = df[df["p"].between(0.005, 0.995)].copy()
    df["mid"] = df["p"]
    df["bid"] = (df["p"] - POLY_HALF_SPREAD).clip(0.001, 0.999)
    df["ask"] = (df["p"] + POLY_HALF_SPREAD).clip(0.001, 0.999)
    df["tk_rate"] = df["cat"].map(POLY_FEE).fillna(0.05)
    df["mk_rate"] = 0.0
    df["ticker"] = df["market"]
    return df


# ---------- money ----------
def kalshi_fee(rate, price):
    """Kalshi: rate x contracts x P x (1-P), rounded UP to the next cent per order. Order = $10 of contracts."""
    n = np.floor(STAKE / np.maximum(price, 0.01))
    return np.ceil(np.round(rate * n * price * (1 - price) * 100, 6)) / 100, n


def bet_returns(price, win, rate, venue, fee_x=1.0):
    """Return on money spent (stake + fee) for buying at `price`, paid $1 per contract if `win`."""
    if venue == "kalshi":
        fee, n = kalshi_fee(rate * fee_x, price)
    else:
        n = STAKE / price
        fee = rate * fee_x * n * price * (1 - price)
    cost = n * price + fee
    return (n * win - cost) / np.maximum(cost, 1e-9)


# ---------- calibration ----------
def calibration(df):
    out = []
    for (venue, cat), g in df.groupby(["venue", "cat"]):
        for hname, (a, b) in HB.items():
            gh = g[(g["h"] >= a) & (g["h"] <= b)].drop_duplicates("ticker")
            if len(gh) < 60:
                continue
            brier = float(((gh["mid"] - gh["y"]) ** 2).mean())
            bins = []
            for lo, hi in [(0, .05), (.05, .15), (.15, .3), (.3, .5), (.5, .7), (.7, .85), (.85, .95), (.95, 1)]:
                x = gh[(gh["mid"] >= lo) & (gh["mid"] < hi)]
                if len(x) >= 15:
                    bins.append(dict(lo=lo, hi=hi, n=int(len(x)), price=round(float(x["mid"].mean()), 3),
                                     won=round(float(x["y"].mean()), 3)))
            out.append(dict(venue=venue, cat=cat, horizon=hname, n=int(len(gh)), events=int(gh["event"].nunique()),
                            brier=round(brier, 4), bins=bins))
    return out


def all_cal(df):
    """Whole-venue price-vs-outcome table (all categories, all horizons, one row per market and horizon)."""
    out = {}
    for venue, g in df.groupby("venue"):
        rows = []
        for lo, hi in [(0, .02), (.02, .05), (.05, .1), (.1, .2), (.2, .3), (.3, .4), (.4, .5), (.5, .6), (.6, .7),
                       (.7, .8), (.8, .9), (.9, .95), (.95, .98), (.98, 1)]:
            x = g[(g["mid"] >= lo) & (g["mid"] < hi)]
            if len(x) >= 30:
                rows.append(dict(lo=lo, hi=hi, n=int(len(x)), price=round(float(x["mid"].mean()), 4),
                                 won=round(float(x["y"].mean()), 4)))
        out[venue] = rows
    return out


# ---------- rules ----------
def build_bets(df):
    """For every row (market x horizon): what buying YES or NO as taker (and as maker on Kalshi) would return."""
    d = df.copy()
    k = d["venue"] == "kalshi"
    rows = []
    for side in ("yes", "no"):
        win = d["y"] if side == "yes" else 1 - d["y"]
        # taker
        px = d["ask"] if side == "yes" else 1 - d["bid"]
        r = pd.DataFrame(dict(venue=d["venue"], cat=d["cat"], event=d["event"], ticker=d["ticker"], h=d["h"],
                              end=d["end"], side=side, mode="taker", price=px, mid=np.where(side == "yes", d["mid"], 1 - d["mid"]),
                              win=win, rate=d["tk_rate"]))
        rows.append(r)
        # maker (Kalshi only): rest at the bid for our side; filled if someone traded through it in the next hour
        px_m = d["bid"] if side == "yes" else 1 - d["ask"]
        # Filled only if a trade went strictly THROUGH our price in the next hour: then every order at our
        # price, including ours at the back of the queue, must have been filled. (A trade exactly at our price
        # may have filled only the orders ahead of us.) This also keeps the bad fills: we mostly get filled
        # when the price moves against us, which is what makes resting orders hard.
        if side == "yes":
            filled = d["next_lo"].notna() & (d["next_lo"] < d["bid"] - 1e-9) if "next_lo" in d else False
        else:
            filled = d["next_hi"].notna() & (d["next_hi"] > d["ask"] + 1e-9) if "next_hi" in d else False
        m = k & filled
        if m.any():
            r = pd.DataFrame(dict(venue=d["venue"][m], cat=d["cat"][m], event=d["event"][m], ticker=d["ticker"][m],
                                  h=d["h"][m], end=d["end"][m], side=side, mode="maker", price=px_m[m],
                                  mid=np.where(side == "yes", d["mid"][m], 1 - d["mid"][m]), win=win[m],
                                  rate=d["mk_rate"][m]))
            rows.append(r)
    b = pd.concat(rows, ignore_index=True)
    b = b[b["price"].between(0.01, 0.99)]
    b["day"] = b["end"].dt.floor("D")
    for fx in (1.0, 2.0):
        col = "ret" if fx == 1 else "ret2"
        parts = []
        for venue, g in b.groupby("venue"):
            parts.append(pd.Series(bet_returns(g["price"].values, g["win"].values, g["rate"].values, venue, fx),
                                   index=g.index))
        b[col] = pd.concat(parts)
    return b


def momentum(df):
    """Late drift: did the price keep moving the same way it had just moved? Adds 'follow'/'fade' tags."""
    piv = df.pivot_table(index="ticker", columns="h", values="mid", aggfunc="first")
    out = {}
    for now, before in ((1, 6), (3, 12), (12, 48), (24, 72), (72, 168)):
        if now in piv and before in piv:
            out[now] = (piv[now] - piv[before]).rename("move")
    return out


def rule_list(cats_by_venue):
    rules = []
    for venue, cats in cats_by_venue.items():
        modes = ("taker", "maker") if venue == "kalshi" else ("taker",)
        for cat in ["all"] + sorted(cats):
            for mode in modes:
                for hname in HB:
                    for lo, hi in BANDS:
                        for side in ("yes", "no", "any"):
                            rules.append(dict(venue=venue, cat=cat, mode=mode, h=hname, lo=lo, hi=hi, side=side,
                                              kind="price"))
                    for mv in (0.05, 0.10):
                        for how in ("follow", "fade"):
                            rules.append(dict(venue=venue, cat=cat, mode=mode, h=hname, lo=0.05, hi=0.95,
                                              side="any", kind=how, move=mv))
    return rules


def pick(b, r, moves):
    a, z = HB[r["h"]]
    x = b[(b["venue"] == r["venue"]) & (b["mode"] == r["mode"]) & (b["h"] >= a) & (b["h"] <= z)]
    if r["cat"] != "all":
        x = x[x["cat"] == r["cat"]]
    if r["kind"] == "price":
        x = x[(x["mid"] >= r["lo"]) & (x["mid"] < r["hi"])]
        if r["side"] != "any":
            x = x[x["side"] == r["side"]]
    else:
        mv = moves.get(z)
        if mv is None:
            return x.iloc[0:0]
        x = x[(x["mid"] >= r["lo"]) & (x["mid"] < r["hi"])]
        m = x["ticker"].map(mv)
        up = m >= r["move"]
        dn = m <= -r["move"]
        follow = (up & (x["side"] == "yes")) | (dn & (x["side"] == "no"))
        fade = (up & (x["side"] == "no")) | (dn & (x["side"] == "yes"))
        x = x[follow if r["kind"] == "follow" else fade]
    return x.drop_duplicates(["ticker", "h"]).drop_duplicates("ticker")


def boot_low(x, pct=5):
    """Lower bound of the mean return (5th percentile = 95% band), resampling whole DAYS: markets decided on the
    same day move together (one big gold move settles every gold and silver ladder at once)."""
    g = x.groupby("day")["ret"].agg(["sum", "count"])
    if len(g) < 5:
        return -1.0
    s, c = g["sum"].values, g["count"].values
    idx = RNG.integers(0, len(g), size=(BOOT, len(g)))
    means = s[idx].sum(1) / c[idx].sum(1)
    return float(np.percentile(means, pct))


def label(r):
    side = {"yes": "YES", "no": "NO", "any": "either side"}[r["side"]]
    cat = "all categories" if r["cat"] == "all" else r["cat"]
    who = "resting order (maker)" if r["mode"] == "maker" else "pay the ask (taker)"
    if r["kind"] == "price":
        return f"{r['venue']} {cat}: buy {side} priced {r['lo'] * 100:.0f}-{r['hi'] * 100:.0f}¢, {r['h']} before, {who}"
    verb = "follow" if r["kind"] == "follow" else "fade"
    return f"{r['venue']} {cat}: {verb} a {r['move'] * 100:.0f}¢+ move, {r['h']} before, {who}"


def evaluate(b, moves):
    cats = {v: set(g["cat"]) for v, g in b.groupby("venue")}
    rules = rule_list(cats)
    cut = {}
    for v, g in b.groupby("venue"):
        days = np.sort(g["day"].dropna().unique())
        cut[v] = days[int(len(days) * SPLIT)] if len(days) > 10 else None
    res = []
    for r in rules:
        x = pick(b, r, moves)
        c = cut.get(r["venue"])
        if c is None or len(x) < 40:
            continue
        tr, te = x[x["day"] < c], x[x["day"] >= c]
        if len(tr) < 40:
            continue
        row = dict(rule=label(r), **{k: r[k] for k in ("venue", "cat", "mode", "h", "lo", "hi", "side", "kind")},
                   train_n=int(len(tr)), train_ret=round(float(tr["ret"].mean()), 4),
                   test_n=int(len(te)), test_ret=round(float(te["ret"].mean()), 4) if len(te) else None,
                   test_ret_2x=round(float(te["ret2"].mean()), 4) if len(te) else None,
                   test_days=int(te["day"].nunique()), test_events=int(te["event"].nunique()),
                   test_win=round(float(te["win"].mean()), 3) if len(te) else None,
                   test_price=round(float(te["price"].mean()), 3) if len(te) else None)
        row["train_low"] = round(boot_low(tr), 4) if row["train_ret"] > 0 and len(tr) >= 30 else None
        row["test_low"] = round(boot_low(te), 4) if len(te) >= 30 and (row["test_ret"] or 0) > 0 else None
        row["test_low_strict"] = round(boot_low(te, 0.5), 4) if row["test_low"] is not None else None
        # both halves must stand on their own (95% band above zero), so a rule that only worked in one
        # stretch of time (a metal that went up every day) doesn't pass. Polymarket can't pass: its history is
        # one price per hour, not a price you could really buy at, so those rules go to a live check instead.
        row["passed"] = bool(r["venue"] == "kalshi" and (row["train_low"] or -1) > 0 and row["test_n"] >= 150
                             and row["test_days"] >= 30 and (row["test_low"] or -1) > 0 and (row["test_ret_2x"] or -1) > 0)
        row["poly_would_pass"] = bool(r["venue"] == "poly" and (row["train_low"] or -1) > 0 and row["test_n"] >= 150
                                      and row["test_days"] >= 30 and (row["test_low"] or -1) > 0)
        res.append(row)
    return res, len(rules), {v: str(c)[:10] for v, c in cut.items()}


# ---------- cross-venue ----------
def cross_venue(k, p):
    """Same NBA/NFL/NHL/MLB game on both venues: line up the hourly prices for the same team."""
    if k.empty or p.empty:
        return {}
    kk = k[k["series"].str.contains("GAME", na=False)].copy()
    pp = p[p["cat"] == "sports"].copy()
    if kk.empty or pp.empty:
        return {}
    # Kalshi KXNBAGAME-26DEC01LALBOS-LAL  ->  (nba, 2026-12-01, LAL)
    ev = kk["event"].str.extract(r"KX([A-Z]+?)GAME-(\d{2})([A-Z]{3})(\d{2})([A-Z]+)$")
    kk["league"] = ev[0].str.lower()
    mon = {m: i for i, m in enumerate(["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV",
                                       "DEC"], 1)}
    kk["date"] = "20" + ev[1] + "-" + ev[2].map(lambda x: f"{mon.get(x, 0):02d}") + "-" + ev[3]
    kk["team"] = kk["ticker"].str.split("-").str[-1].str.lower()
    # Polymarket slug nba-lal-bos-2026-12-01: outcome 0 (our "YES") is the first team
    sl = pp["slug"].str.extract(r"^([a-z]+)-([a-z]+)-([a-z]+)-(\d{4}-\d{2}-\d{2})$")
    pp["league"], pp["team"], pp["date"] = sl[0], sl[1], sl[3]
    pp = pp.dropna(subset=["league", "team", "date"])
    j = kk.merge(pp[["league", "team", "date", "ts_utc", "mid", "y", "ticker"]].rename(
        columns={"mid": "p_poly", "y": "y_poly", "ticker": "poly_market"}), on=["league", "team", "date", "ts_utc"])
    if j.empty:
        return dict(matched_games=0)
    j = j[j["y"] == j["y_poly"]]          # same team, same result: a correct match
    j["gap"] = j["mid"] - j["p_poly"]
    # a "gap trade": buy YES on the cheaper venue and NO on the dearer one; locked profit if gap > costs
    k_yes_cost = j["ask"] + 0.07 * j["ask"] * (1 - j["ask"])
    k_no_cost = (1 - j["bid"]) + 0.07 * j["bid"] * (1 - j["bid"])
    p_yes_cost = j["p_poly"] + POLY_HALF_SPREAD + 0.05 * j["p_poly"] * (1 - j["p_poly"])
    p_no_cost = (1 - j["p_poly"]) + POLY_HALF_SPREAD + 0.05 * j["p_poly"] * (1 - j["p_poly"])
    lock = np.maximum(1 - (k_yes_cost + p_no_cost), 1 - (p_yes_cost + k_no_cost))
    first = j.sort_values("h").drop_duplicates("ticker")
    return dict(
        matched_games=int(j["event"].nunique()), matched_hours=int(len(j)),
        mean_abs_gap=round(float(j["gap"].abs().mean()), 4),
        share_gap_over_3c=round(float((j["gap"].abs() > 0.03).mean()), 3),
        share_locked_profit=round(float((lock > 0).mean()), 4),
        mean_locked_profit_when_positive=round(float(lock[lock > 0].mean()), 4) if (lock > 0).any() else 0,
        brier_kalshi_1h=round(float(((first["mid"] - first["y"]) ** 2).mean()), 4),
        brier_poly_1h=round(float(((first["p_poly"] - first["y"]) ** 2).mean()), 4),
        note="Polymarket history is one price per hour (not the real bid/ask), so locked profits shown are upper bounds.")


def write_rules(passed, k):
    """Passed price rules (Kalshi) become paper bettors in bot/pm_bets.py, with the series to watch per category."""
    keep = [r for r in passed if r["venue"] == "kalshi" and r["kind"] == "price"]
    keep.sort(key=lambda r: (not r.get("strict"), -(r["test_low"] or 0)))
    rules = []
    for r in keep[:MAX_PAPER]:
        a, b = HB[r["h"]]
        name = f"{r['cat']}-{r['mode']}-{r['side']}-{int(r['lo'] * 100)}-{int(r['hi'] * 100)}-{r['h']}"
        rules.append(dict(name=name, label=r["rule"], venue="kalshi", cat=r["cat"], mode=r["mode"], side=r["side"],
                          lo=r["lo"], hi=r["hi"], hmin=a, hmax=b, test_ret=r["test_ret"], test_low=r["test_low"],
                          test_n=r["test_n"], strict=r.get("strict", False)))
    series = {}
    if not k.empty:
        v = k.drop_duplicates("ticker").copy()
        v["volume"] = pd.to_numeric(v["volume"], errors="coerce").fillna(0)
        for c, g in v.groupby("cat"):
            series[c] = list(g.groupby("series")["volume"].sum().sort_values(ascending=False).index)
    RULES_OUT.parent.mkdir(parents=True, exist_ok=True)
    RULES_OUT.write_text(json.dumps(dict(note="Written by bot/pm_study.py; read by bot/pm_bets.py. Paper only.",
                                         rules=rules, series=series), indent=1), encoding="utf-8")


def main():
    k, p = load_kalshi(), load_poly()
    df = pd.concat([x for x in (k, p) if not x.empty], ignore_index=True)
    if df.empty:
        print("no data yet")
        return
    summary = {v: dict(markets=int(g["ticker"].nunique()), events=int(g["event"].nunique()),
                       first=str(g["end"].min())[:10], last=str(g["end"].max())[:10],
                       by_cat={c: int(n) for c, n in g.drop_duplicates("ticker")["cat"].value_counts().items()})
               for v, g in df.groupby("venue")}
    cal, whole = calibration(df), all_cal(df)
    b = build_bets(df)
    moves = momentum(df)
    res, tried, cut = evaluate(b, moves)
    passed = [r for r in res if r["passed"]]
    poly_maybe = [r for r in res if r.get("poly_would_pass")]
    for r in passed:      # with ~1,500 rules tried, a few pass by luck; "strict" asks for a 99.5% band instead
        r["strict"] = bool((r.get("test_low_strict") or -1) > 0)
    # baseline: average return of every taker bet, by venue/category/price (the favourite-longshot picture)
    base = []
    for (venue, mode, side), g in b.groupby(["venue", "mode", "side"]):
        for lo, hi in BANDS:
            x = g[(g["mid"] >= lo) & (g["mid"] < hi)]
            if len(x) >= 50:
                base.append(dict(venue=venue, mode=mode, side=side, lo=lo, hi=hi, n=int(len(x)),
                                 ret=round(float(x["ret"].mean()), 4), win=round(float(x["win"].mean()), 3),
                                 price=round(float(x["price"].mean()), 3)))
    xv = cross_venue(k, p)
    best_test = sorted([r for r in res if r["test_n"] >= 150], key=lambda r: -(r["test_ret"] or -9))[:25]
    out = dict(summary=summary, split_day=cut, rules_tried=tried, rules_scored=len(res), passed=passed,
               poly_would_pass=poly_maybe,
               expected_by_luck=round(len(res) * 0.05 * 0.5, 1), best_test=best_test, baseline=base,
               calibration_all=whole, calibration=cal, cross_venue=xv)
    write_rules(passed, k)
    OUT_J.parent.mkdir(exist_ok=True)
    OUT_J.write_text(json.dumps(out, indent=1, default=str), encoding="utf-8")
    L = ["# Prediction-market study (generated by bot/pm_study.py)", ""]
    for v, s in summary.items():
        L.append(f"- **{v}**: {s['markets']:,} markets in {s['events']:,} events, {s['first']} to {s['last']}; "
                 + ", ".join(f"{c} {n:,}" for c, n in s["by_cat"].items()))
    L += ["", f"Rules tried: {tried:,}; scored: {len(res):,}; passed: {len(passed)}; split day: {cut}", "",
          "## Passed", ""]
    L += [f"- {r['rule']}: test {r['test_ret'] * 100:+.1f}% on {r['test_n']} bets (low {r['test_low'] * 100:+.1f}%), "
          f"2x fees {r['test_ret_2x'] * 100:+.1f}%, train {r['train_ret'] * 100:+.1f}%{' STRICT' if r['strict'] else ''}" for r in passed] or ["- none"]
    L += ["", f"## Polymarket rules that would pass if its prices were tradable ({len(poly_maybe)})", ""]
    L += [f"- {r['rule']}: test {r['test_ret'] * 100:+.1f}% n={r['test_n']}, train {r['train_ret'] * 100:+.1f}%"
          for r in poly_maybe[:20]]
    L += ["", "## Best on test (any)", ""]
    L += [f"- {r['rule']}: test {r['test_ret'] * 100:+.1f}% n={r['test_n']} days={r['test_days']}, train "
          f"{r['train_ret'] * 100:+.1f}% n={r['train_n']}" for r in best_test]
    L += ["", "## Whole-venue calibration", ""]
    for v, rows in whole.items():
        L.append(f"**{v}**: " + "; ".join(f"{r['price'] * 100:.1f}¢→won {r['won'] * 100:.1f}% (n={r['n']})" for r in rows))
    L += ["", "## Returns of every bet by price (after fees)", ""]
    L += [f"- {r['venue']} {r['mode']} {r['side']} {r['lo'] * 100:.0f}-{r['hi'] * 100:.0f}¢: {r['ret'] * 100:+.1f}% "
          f"(won {r['win'] * 100:.0f}% at avg {r['price'] * 100:.0f}¢, n={r['n']})" for r in base]
    L += ["", "## Cross-venue", "", json.dumps(xv, indent=1)]
    OUT_M.write_text("\n".join(L) + "\n", encoding="utf-8")
    (ROOT / "data" / "pm" / "study.json").write_text(json.dumps(dict(
        summary=summary, rules_tried=tried, calibration_all=whole,
        passed_kalshi=len([r for r in passed if r["venue"] == "kalshi"]),
        passed_poly=len([r for r in passed if r["venue"] == "poly"])), indent=1, default=str), encoding="utf-8")
    print("\n".join(L[:40]))


if __name__ == "__main__":
    main()
