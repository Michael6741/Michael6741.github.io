"""Market knowledge for the bot's memory (the Obsidian vault in vault/).

Two jobs:
  1. History notes (vault/Market/*.md), rebuilt from the full daily price history in data/history/:
     bull and bear markets, every big crash, volatility, halving cycles, seasonality, and how well
     simple signals predicted the next 30 and 90 days.
  2. "Market now" (vault/Market/Market now.md), rebuilt every run: where BTC and ETH stand against
     their own history, and what happened next on the most similar days in the past (analogs).

All of this is context for reviews and for you. None of it changes what the bot trades: Twin Trend's
rules decide every trade (see vault/Rules/How the bot learns.md).

Data: data/history/BTC.csv (2010 on) and ETH.csv (2015 on), Coin Metrics community data to
2026-05-23 then Yahoo Finance; paper.py appends each new daily close.
    python3 bot/market.py      # rebuild all market notes from data/history
"""
import sys
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import pandas as pd
import requests

ROOT = Path(__file__).resolve().parent.parent
HIST = ROOT / "data" / "history"
HALVINGS = ["2012-11-28", "2016-07-09", "2020-05-11", "2024-04-20"]
NEXT_HALVING = "2028-04 (estimate)"
FEATS = {"dist50": "distance from 50-day average", "vol30": "30-day volatility (yearly)",
         "dd": "drop from all-time high", "mom90": "90-day change"}


# ---------- data ----------
def load(coin):
    p = HIST / f"{coin}.csv"
    s = pd.read_csv(p, parse_dates=["date"], index_col="date")["close"]
    return s[~s.index.duplicated(keep="last")].sort_index()


def append_closes(close):
    """Add completed daily closes from the bot's live download to data/history. Returns the full series."""
    out = {}
    for c in close.columns:
        p = HIST / f"{c}.csv"
        if not p.exists():
            continue
        h = load(c)
        new = close[c].dropna()
        new = new[new.index > h.index[-1]]
        if len(new):
            h = pd.concat([h, new])
            HIST.mkdir(parents=True, exist_ok=True)
            h.rename("close").round(6).to_csv(p, index_label="date")
        out[c] = h
    return out


def features(s):
    r = s.pct_change(fill_method=None)
    return pd.DataFrame({"close": s, "dist50": s / s.rolling(50).mean() - 1,
                         "vol30": r.ewm(span=30).std() * np.sqrt(365),
                         "dd": s / s.cummax() - 1, "mom90": s / s.shift(90) - 1,
                         "fwd30": s.shift(-30) / s - 1, "fwd90": s.shift(-90) / s - 1})


def fear_greed():
    """Crypto Fear & Greed index (alternative.me). Context only; None when unreachable."""
    try:
        r = requests.get("https://api.alternative.me/fng/", params={"limit": 1}, timeout=10)
        r.raise_for_status()
        d = r.json()["data"][0]
        return {"value": int(d["value"]), "label": d["value_classification"]}
    except Exception:
        return None


# ---------- formatting ----------
def pc(x, signed=True):
    if x is None or (isinstance(x, float) and np.isnan(x)):
        return "n/a"
    return f"{x:+.0%}" if signed else f"{x:.0%}"


def usd(x):
    return f"${x:,.0f}" if x >= 100 else f"${x:,.2f}"


def fm(d):
    lines = ["---"] + [f"{k}: {v}" if not isinstance(v, str) or k == "tags" else f'{k}: "{v}"' for k, v in d.items()] + ["---", ""]
    return "\n".join(lines)


def write(vault, name, text):
    p = Path(vault) / "Market" / f"{name}.md"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text)


FOOT = ("\n---\nBuilt by `bot/market.py` from daily closes in `data/history/`. Context for reviews, not a "
        "trading rule. See [[How the bot learns]].\n")


# Events (vault/Events) by date range, so tables link into the graph
EVENTS = [("2011-06-01", "2011-12-31", "2011 bubble burst"), ("2013-11-01", "2015-12-31", "Mt. Gox collapse (2014)"),
          ("2017-01-01", "2017-12-17", "2017 bubble"), ("2017-12-16", "2018-12-31", "2018 crypto winter"),
          ("2020-02-01", "2020-03-31", "Covid crash (March 2020)"), ("2020-10-01", "2021-11-30", "2021 bull run"),
          ("2022-04-01", "2022-06-30", "2022 Terra-Luna collapse"), ("2022-09-10", "2022-09-30", "The Merge (2022)"),
          ("2022-11-01", "2022-11-30", "FTX collapse (2022)"), ("2024-01-01", "2024-03-31", "Spot Bitcoin ETFs approved (2024)"),
          ("2025-10-01", "2099-01-01", "2025-26 bear market")]


def event_for(*dates):
    """Wiki links to events that overlap any of these dates."""
    out = []
    for a, b, n in EVENTS:
        if any(d is not None and pd.Timestamp(a) <= d <= pd.Timestamp(b) for d in dates) and f"[[{n}]]" not in out:
            out.append(f"[[{n}]]")
    return ", ".join(out)


# ---------- analysis ----------
def drawdowns(s, min_depth=0.3):
    """Every fall of at least min_depth from an all-time high: peak, bottom, depth, recovery."""
    ath = s.cummax()
    dd = s / ath - 1
    out, i, n = [], 0, len(s)
    while i < n:
        if dd.iloc[i] < 0:
            start = i - 1
            j = i
            while j < n and dd.iloc[j] < 0:
                j += 1
            seg = dd.iloc[i:j]
            if seg.min() <= -min_depth:
                tr = seg.idxmin()
                out.append({"peak": s.index[start], "peak_px": s.iloc[start], "bottom": tr, "bottom_px": s[tr],
                            "depth": seg.min(), "days_down": (tr - s.index[start]).days,
                            "recovered": s.index[j] if j < n else None,
                            "days_to_recover": (s.index[j] - tr).days if j < n else None})
            i = j
        else:
            i += 1
    return out


def regimes(s, down=0.5, up=1.0):
    """Big bull and bear phases: a bear is confirmed once price is `down` below the last high, a bull
    once it is `up` above the last low. Phases run high to low and low to high."""
    phases, mode, ext, ext_d, start = [], "bull", s.iloc[0], s.index[0], s.index[0]
    start_px = s.iloc[0]
    for d, p in s.items():
        if mode == "bull":
            if p > ext:
                ext, ext_d = p, d
            elif p <= ext * (1 - down):
                phases.append(("Bull", start, ext_d, start_px, ext))
                mode, start, start_px, ext, ext_d = "bear", ext_d, ext, p, d
        else:
            if p < ext:
                ext, ext_d = p, d
            elif p >= ext * (1 + up):
                phases.append(("Bear", start, ext_d, start_px, ext))
                mode, start, start_px, ext, ext_d = "bull", ext_d, ext, p, d
    phases.append((mode.title() + " (current)", start, s.index[-1], start_px, s.iloc[-1]))
    return [p for p in phases if p[2] > p[1]]


def bucket_table(f, col, edges, labels):
    g = f.dropna(subset=[col, "fwd30"]).copy()
    g["b"] = pd.cut(g[col], edges, labels=labels)
    rows = []
    for b, x in g.groupby("b", observed=True):
        y = x["fwd90"].dropna()
        rows.append(f"| {b} | {len(x):,} | {pc(x.fwd30.median())} | {(x.fwd30 > 0).mean():.0%} | "
                    f"{pc(y.median()) if len(y) else 'n/a'} | {pc(x.fwd30.quantile(0.1))} |")
    return ("| When | Days | Next 30d (median) | Up after 30d | Next 90d (median) | Bad case 30d (worst 10%) |\n"
            "|---|---|---|---|---|---|\n" + "\n".join(rows))


def bucket_stats(f, col, lo, hi):
    x = f[(f[col] > lo) & (f[col] <= hi)].dropna(subset=["fwd30"])
    return {"n": len(x), "up": (x.fwd30 > 0).mean(), "med": x.fwd30.median(), "bad": x.fwd30.quantile(0.1),
            "med90": x.fwd90.dropna().median()}


def analogs(f, k=15, gap=30):
    """Past days most like the latest one (by rank on each feature), spaced gap days apart."""
    cols = list(FEATS)
    hist = f.dropna(subset=cols + ["fwd30"]).copy()
    today = f[cols].iloc[-1]
    if hist.empty or today.isna().any():
        return None
    ranks = hist[cols].rank(pct=True)
    tr = pd.Series({c: (hist[c] < today[c]).mean() for c in cols})
    dist = ((ranks - tr) ** 2).sum(axis=1).sort_values()
    picked = []
    for d in dist.index:
        if all(abs((d - p).days) >= gap for p in picked):
            picked.append(d)
        if len(picked) == k:
            break
    a = hist.loc[picked]
    return {"dates": [d.strftime("%Y-%m-%d") for d in sorted(picked)], "pct_rank": tr.to_dict(),
            "fwd30_med": float(a.fwd30.median()), "fwd30_up": float((a.fwd30 > 0).mean()),
            "fwd30_worst": float(a.fwd30.min()), "fwd30_best": float(a.fwd30.max()),
            "fwd90_med": float(a.fwd90.dropna().median()) if a.fwd90.notna().any() else None,
            "fwd90_up": float((a.fwd90.dropna() > 0).mean()) if a.fwd90.notna().any() else None,
            "trend_on_30d": float(np.mean([(f.loc[d:d + pd.Timedelta(days=30), "dist50"] > 0).any() for d in picked])),
            "base30_up": float((hist.fwd30 > 0).mean())}


# ---------- notes ----------
def coin_note(vault, c, s):
    f = features(s)
    last = f.iloc[-1]
    yr = s.resample("YE").last()
    first = s.iloc[0]
    yrows = []
    for i, (d, v) in enumerate(yr.items()):
        prev = yr.iloc[i - 1] if i else first
        lo = s[str(d.year)]
        yrows.append(f"| {d.year} | {pc(v / prev - 1)} | {pc((lo / lo.cummax() - 1).min())} | {usd(v)} |")
    above = (f.dist50 > 0).mean()
    vol = f.vol30.dropna()
    since = s.index[0].strftime("%Y-%m-%d")
    write(vault, c, fm({"type": "market", "coin": c, "data_from": since, "data_to": s.index[-1].strftime("%Y-%m-%d"),
                        "tags": "[market]"}) + f"""# {c}

Daily closes from {since} to {s.index[-1]:%Y-%m-%d} ({len(s):,} days).

## Where it stands
- Last close {usd(last.close)}, {pc(last.dist50)} from its 50-day average ({'above, trend on' if last.dist50 > 0 else 'below, trend off'})
- {pc(last.dd)} from its all-time high of {usd(s.max())} ({s.idxmax():%Y-%m-%d})
- 90-day change {pc(last.mom90)}; 30-day volatility {pc(last.vol30, False)} a year
- Live view: [[Market now]]

## Character
- Above its 50-day average {above:.0%} of all days. That's the share of time [[Twin Trend]] could hold it.
- Typical yearly volatility {vol.median():.0%} (calm 10% of days under {vol.quantile(0.1):.0%}, wild 10% over {vol.quantile(0.9):.0%}). The S&P 500 is usually 15 to 20%.
- Worst fall from a high: {pc(f.dd.min())}. Big falls are listed in [[Crashes and recoveries]].

## Year by year
| Year | Return | Worst drop in year | Year-end |
|---|---|---|---|
{chr(10).join(yrows)}

See also: [[Bull and bear markets]] · [[Signal stats]] · [[Volatility history]] · [[Market events]]
Concepts: [[Volatility]] · [[Drawdown]] · [[All-time high]] · [[50-day moving average]] · [[Market regime]]
""" + FOOT)


def build_notes(vault, hist):
    vault = Path(vault)
    for c, s in hist.items():
        coin_note(vault, c, s)
    btc = hist["BTC"]
    eth = hist.get("ETH")

    # bull and bear markets
    parts = []
    for c, s in hist.items():
        rows = []
        for kind, a, b, pa, pb in regimes(s):
            link = "[[Bull market\\|" if kind.startswith("Bull") else "[[Bear market\\|"
            rows.append(f"| {link}{kind}]] | {a:%Y-%m-%d} | {b:%Y-%m-%d} | {(b - a).days:,} | {usd(pa)} → {usd(pb)} | {pc(pb / pa - 1)} | {event_for(a, b)} |")
        n_bull = [r for r in regimes(s) if r[0] == "Bull"]
        n_bear = [r for r in regimes(s) if r[0] == "Bear"]
        parts.append(f"""## {c}
| Phase | From | To | Days | Price | Move | Events |
|---|---|---|---|---|---|---|
{chr(10).join(rows)}

Completed bulls lasted {np.median([(b - a).days for _, a, b, _, _ in n_bull]):.0f} days at the median; bears {np.median([(b - a).days for _, a, b, _, _ in n_bear]):.0f} days.
""")
    write(vault, "Bull and bear markets", fm({"type": "market", "tags": "[market]"}) + f"""# Bull and bear markets

A bear market here is a fall of at least 50% from a high; a bull market is a rise of at least 100% from a low. Stocks use 20% both ways, but crypto is about four times as jumpy, so smaller moves are just noise inside a bigger trend. Each phase runs from the high to the low (bear) or the low to the high (bull).

{chr(10).join(parts)}
## What this means for the bot
- [[Twin Trend]] is built to sit out bears (price below the 50-day average) and ride bulls. Its biggest weakness is the first weeks of a new bull, when it waits for the trend to show, and sharp drops inside a bull, which cause whipsaws.
- Bears in crypto have lasted about a year and cut prices 70 to 90%. Holding through them is what the bot avoids.

Concepts: [[Market regime]] · [[Bull market]] · [[Bear market]] · [[Trend following]] · [[Cash as a position]] · [[Market events]]
""" + FOOT)

    # crashes
    parts = []
    for c, s in hist.items():
        rows = [f"| {x['peak']:%Y-%m-%d} | {usd(x['peak_px'])} | {x['bottom']:%Y-%m-%d} | {usd(x['bottom_px'])} | {pc(x['depth'])} | "
                f"{event_for(x['peak'], x['bottom'])} | "
                f"{x['days_down']:,} | {x['recovered'].strftime('%Y-%m-%d') if x['recovered'] is not None else 'not yet'} | "
                f"{x['days_to_recover'] if x['days_to_recover'] is not None else (s.index[-1] - x['bottom']).days}{'' if x['recovered'] is not None else '+'} |"
                for x in drawdowns(s, 0.3)]
        parts.append(f"## {c}: every fall of 30% or more from an all-time high\n| Peak | Price | Bottom | Price | Fall | Event | Days falling | Back to the high | Days to recover |\n|---|---|---|---|---|---|---|---|---|\n" + "\n".join(rows) + "\n")
    write(vault, "Crashes and recoveries", fm({"type": "market", "tags": "[market]"}) + f"""# Crashes and recoveries

{chr(10).join(parts)}
## Lessons
- Big falls take months to reach bottom and often years to recover. A strategy that cuts the fall in half needs far less time to get back.
- How [[Twin Trend]] and the 20 tested methods did in the named crashes: [[Strategy shootout (Dec 2026)]].

Concepts: [[Drawdown]] · [[All-time high]] · [[Bear market]] · [[Risk management]] · [[Lesson - Holding wins on return, not on risk]]
""" + FOOT)

    # volatility
    rows = []
    for c, s in hist.items():
        f = features(s)
        rows.append(f"### {c}\n" + bucket_table(f, "vol30", [0, 0.4, 0.6, 0.8, 1.2, 99],
                                                  ["under 40%", "40-60%", "60-80%", "80-120%", "over 120%"]) + "\n")
    fb = features(btc)
    calm, wild = bucket_stats(fb, "vol30", 0, 0.4), bucket_stats(fb, "vol30", 1.2, 99)
    write(vault, "Volatility history", fm({"type": "market", "tags": "[market]"}) + f"""# Volatility history

How wild the market was (30-day volatility, yearly), and what happened over the next 30 and 90 days. "Up after 30d" is the share of days that were higher 30 days later.

{chr(10).join(rows)}
## Lessons
- For BTC, calm markets (under 40%) were followed by a higher month {calm['up']:.0%} of the time (median {pc(calm['med'])}); very wild ones (over 120%) only {wild['up']:.0%} of the time, with a bad case of {pc(wild['bad'])} in 30 days.
- That supports how [[Twin Trend]] uses volatility: it holds more when calm and shrinks its position when markets get wild (40% risk budget), rather than trying to predict direction from it.
- BTC volatility now: {pc(fb.vol30.iloc[-1], False)} a year, higher than {(fb.vol30 < fb.vol30.iloc[-1]).mean():.0%} of past days.

Concepts: [[Volatility]] · [[Volatility targeting]] · [[Position sizing]] · [[Lesson - Calm markets were better to hold]]
""" + FOOT)

    # signal stats
    sections = []
    for c, s in hist.items():
        f = features(s)
        sections.append(f"""## {c}
### Distance from the 50-day average (Twin Trend's signal)
{bucket_table(f, "dist50", [-9, -0.2, -0.1, 0, 0.1, 0.2, 99], ["20%+ below", "10-20% below", "0-10% below", "0-10% above", "10-20% above", "20%+ above"])}

### 90-day change (momentum)
{bucket_table(f, "mom90", [-9, -0.3, 0, 0.3, 1, 999], ["down 30%+", "down 0-30%", "up 0-30%", "up 30-100%", "up 100%+"])}

### Drop from the all-time high
{bucket_table(f, "dd", [-1.01, -0.75, -0.5, -0.3, -0.1, 0.001], ["75%+ below", "50-75% below", "30-50% below", "10-30% below", "within 10%"])}
""")
    base = (fb.fwd30.dropna() > 0).mean()
    ab, be = bucket_stats(fb, "dist50", 0, 99), bucket_stats(fb, "dist50", -9, 0)
    deep, bot = bucket_stats(fb, "dist50", -9, -0.2), bucket_stats(fb, "dd", -1.01, -0.75)
    write(vault, "Signal stats", fm({"type": "market", "tags": "[market]"}) + f"""# Signal stats

For every day in history: what the market looked like, and what happened over the next 30 and 90 days. This is the raw material for testing ideas. Over all days, BTC was higher 30 days later {base:.0%} of the time, so a signal is only interesting if it moves that number a lot.

Read with care: neighbouring days overlap (day 1 and day 2 share 29 of their next 30 days), so the real number of independent cases is about 30 times smaller than "Days". A pattern here is a lead to test, not a rule.

{chr(10).join(sections)}
## What the numbers say (BTC)
- Trend shows up: above its 50-day average, BTC was higher 30 days later {ab['up']:.0%} of the time (median next 90 days {pc(ab['med90'])}); below it, {be['up']:.0%} (median next 90 days {pc(be['med90'])}). The gap is modest for any one month. Twin Trend's edge comes mostly from being out of the market during long bears, not from calling the next month.
- 20% or more below the average, the bad case for the next 30 days was {pc(deep['bad'])}. That's the zone Twin Trend sits out.
- Days 75%+ below the all-time high were followed by strong 90-day gains (median {pc(bot['med90'])}), but nearly all of them come from four bear-market bottoms, so it's four cases, not {bot['n']:,}. Buying dips failed every test in the [[Strategy shootout (Dec 2026)]].

Concepts: [[50-day moving average]] · [[Momentum]] · [[Mean reversion]] · [[Trend following]] · [[Lesson - Few independent cases]] · [[Lesson - Buying dips failed]] · [[Backtesting]]
""" + FOOT)

    # halvings
    hrows = []
    for h in HALVINGS:
        d = pd.Timestamp(h)
        if d < btc.index[0]:
            continue
        p0 = btc[btc.index >= d].iloc[0]
        def after(n):
            x = btc[btc.index >= d + pd.Timedelta(days=n)]
            return pc(x.iloc[0] / p0 - 1) if len(x) else "n/a"
        before = btc[btc.index <= d - pd.Timedelta(days=365)]
        hrows.append(f"| {h} | {usd(p0)} | {pc(p0 / before.iloc[-1] - 1) if len(before) else 'n/a'} | {after(180)} | {after(365)} | {after(540)} | {after(730)} |")
    write(vault, "Halving history", fm({"type": "market", "tags": "[market]"}) + f"""# Halving history

Every four years the new-bitcoin reward halves. Past halvings and what BTC did around them:

| Halving | BTC price | Year before | +6 months | +1 year | +18 months | +2 years |
|---|---|---|---|---|---|---|
{chr(10).join(hrows)}

Next halving: {NEXT_HALVING}.

## Lessons
- So far, peaks came 12 to 18 months after each halving and bears followed. But there are only four data points, and the pattern has weakened as the market grew. In the [[Strategy shootout (Dec 2026)]], [[Halving cycle]] passed 5 of 6 tests but failed the luck test.
- Open idea: [[Halving cycle as a filter]].

Concepts: [[Bitcoin halving]] · [[Luck test]] · [[Market regime]] · Events: [[Spot Bitcoin ETFs approved (2024)]] · [[2021 bull run]] · [[2017 bubble]]
""" + FOOT)

    # seasonality
    rows = []
    r = btc.pct_change(fill_method=None)
    m = btc.resample("ME").last().pct_change(fill_method=None).dropna()
    for i in range(1, 13):
        x = m[m.index.month == i]
        rows.append(f"| {pd.Timestamp(2000, i, 1):%b} | {len(x)} | {pc(x.median())} | {(x > 0).mean():.0%} |")
    wd = r.groupby(r.index.dayofweek).mean()
    write(vault, "Seasonality", fm({"type": "market", "tags": "[market]"}) + f"""# Seasonality (BTC)

| Month | Years | Median month | Up months |
|---|---|---|---|
{chr(10).join(rows)}

Average daily move by weekday: {', '.join(f"{pd.Timestamp(2024, 1, 1 + i):%a} {v:+.2%}" for i, v in wd.items())}.

## Lessons
- With about 15 samples per month, none of these differences survive a luck test. Day-of-week and turn-of-month methods failed in the [[Strategy shootout (Dec 2026)]]. Kept here so nobody builds a strategy on them by accident.

Concepts: [[Lesson - Calendar effects are noise]] · [[Overfitting]] · [[Day-of-week]] · [[Turn of the month]]
""" + FOOT)

    write(vault, "Market data", fm({"type": "index", "tags": "[market]"}) + f"""# Market data

Facts about how BTC and ETH have behaved, rebuilt from the full price history every day. Use them to come up with ideas and to sanity-check reviews; the bot itself only trades [[Twin Trend]].

- [[Market now]]: today against history, plus what happened next in the most similar past markets (updated every hour)
- [[BTC]] and [[ETH]]: year by year, character, where they stand
- [[Bull and bear markets]]: every phase since 2010
- [[Crashes and recoveries]]: every 30%+ fall, how deep, how long
- [[Volatility history]]: calm vs wild markets and what followed
- [[Signal stats]]: trend, momentum and drop-from-high vs the next 30 and 90 days
- [[Halving history]] and [[Seasonality]]

Data: BTC {btc.index[0]:%Y-%m-%d} to {btc.index[-1]:%Y-%m-%d}{f", ETH {eth.index[0]:%Y-%m-%d} on" if eth is not None else ""}. Coin Metrics community data to 2026-05-23, Yahoo Finance and Coinbase after. Prices before 2013 come from thin exchanges.

Also: [[Concepts]] · [[Market events]] · [[Lessons learned]]
""" + FOOT)


def market_now(vault, hist, fg=None):
    """Hourly note: each coin vs its history + analogs. Returns a summary for the journal/dashboard."""
    out, parts = {}, []
    for c, s in hist.items():
        f = features(s)
        a = analogs(f)
        last = f.iloc[-1]
        reg = regimes(s)[-1][0]
        out[c] = {"dist50": float(last.dist50), "dd": float(last.dd), "vol30": float(last.vol30),
                  "mom90": float(last.mom90), "analogs": a, "regime": "bull" if reg.startswith("Bull") else "bear",
                  "event": event_for(s.index[-1])}
        if a is None:
            continue
        pr = a["pct_rank"]
        head = f"[[{c}]] on {s.index[-1]:%Y-%m-%d}: " + ("[[Bull market]]" if out[c]["regime"] == "bull" else "[[Bear market]]")
        if out[c]["event"]:
            head += ", " + out[c]["event"]
        parts.append(f"""## {head}
| Measure | Now | Higher than this share of past days |
|---|---|---|
| [[50-day moving average\\|{FEATS['dist50']}]] | {pc(last.dist50)} | {pr['dist50']:.0%} |
| [[Volatility\\|{FEATS['vol30']}]] | {pc(last.vol30, False)} | {pr['vol30']:.0%} |
| [[All-time high\\|{FEATS['dd']}]] | {pc(last.dd)} | {pr['dd']:.0%} |
| [[Momentum\\|{FEATS['mom90']}]] | {pc(last.mom90)} | {pr['mom90']:.0%} |

**The {len(a['dates'])} most similar past days** (at least a month apart) were followed by:
- Next 30 days: median {pc(a['fwd30_med'])}, higher {a['fwd30_up']:.0%} of the time (all days: {a['base30_up']:.0%}), range {pc(a['fwd30_worst'])} to {pc(a['fwd30_best'])}
- Next 90 days: median {pc(a['fwd90_med'])}, higher {pc(a['fwd90_up'], False)} of the time
- Price got back above its 50-day average within 30 days in {a['trend_on_30d']:.0%} of them

Similar days: {', '.join(a['dates'])}

> [!warning] History, not a forecast
> Tested walk-forward from 2019, these readings didn't predict the next month: when they said "higher 50-75% of the time", the price was higher only about half the time (BTC: 51%). See [[Lesson - Similar past days were a coin flip]].
""")
    fgl = f"- Crypto [[Fear and Greed index]]: **{fg['value']} ({fg['label']})**. 0 is extreme fear, 100 extreme greed.\n" if fg else ""
    write(vault, "Market now", fm({"type": "market", "updated": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
                                   "tags": "[market]"}) + f"""# Market now

> Rebuilt by the bot every hour. Context only: [[Twin Trend]]'s rules make every trade, and this note can't change them.

{fgl}
{chr(10).join(parts)}
## How to read this
- [[Similar past markets]] are matched on all four measures at once, by how unusual each is versus history. 15 cases is a small sample; treat a lopsided result as a lead, not a forecast.
- If the analogs keep disagreeing with the bot, write it up in the [[Ideas inbox]] so the next review can test it properly.

More history: [[Market data]] · [[Signal stats]] · Concepts: [[Market regime]] · [[Market sentiment]] · [[Lesson - Few independent cases]]
""" + FOOT)
    out["fear_greed"] = fg
    return out


def one_liner(m):
    """Short 'history says' sentence for the daily journal."""
    bits = []
    for c in ("BTC", "ETH"):
        a = (m.get(c) or {}).get("analogs")
        if a:
            bits.append(f"{c}: the 15 most similar past days were higher 30 days later {a['fwd30_up']:.0%} of the time "
                        f"(median {pc(a['fwd30_med'])})")
    fg = m.get("fear_greed")
    s = "; ".join(bits) + " (history, not a forecast)." if bits else ""
    if fg:
        s += f" Fear & Greed: {fg['value']} ({fg['label']})."
    return s.strip()


if __name__ == "__main__":
    vault = sys.argv[1] if len(sys.argv) > 1 else str(ROOT / "vault")
    h = {c: load(c) for c in ("BTC", "ETH")}
    build_notes(vault, h)
    market_now(vault, h, fear_greed())
    print("market notes written to", Path(vault) / "Market")
