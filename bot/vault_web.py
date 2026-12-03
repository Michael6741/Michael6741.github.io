"""Grow the Obsidian vault into a dense, linked 'brain': coins, years, months, market cycles, events,
indicators, people and firms, risks, and findings from the 1.24M-trade database.

Every number is measured from data/history and data/tradedb; background facts come from
bot/vault_knowledge.py. Notes are regenerated in full on each run (safe to re-run).
Run:  python3 bot/vault_web.py
"""
import json
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import agents as A  # noqa: E402
import market as MK  # noqa: E402
import team as T  # noqa: E402
import vault_knowledge as K  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
V = ROOT / "vault"
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
STRAT_FAMILY = {"Trend": "Trend following", "Mean reversion": "Mean reversion", "Volatility": "Volatility", "Calendar": "Seasonality",
                "On-chain": "On-chain data", "Cross-asset": "ETH-BTC ratio"}
written = []


# ---------- helpers ----------
def pc(x, signed=True, d=0):
    if x is None or (isinstance(x, float) and not np.isfinite(x)):
        return "n/a"
    return f"{x:+.{d}%}" if signed else f"{x:.{d}%}"


def usd(x):
    if x is None or not np.isfinite(x):
        return "n/a"
    return f"${x:,.0f}" if x >= 100 else (f"${x:,.2f}" if x >= 1 else f"${x:.4f}")


def write(folder, name, fm, body):
    p = V / folder / f"{name}.md"
    p.parent.mkdir(parents=True, exist_ok=True)
    lines = ["---"]
    for k, v in fm.items():
        if isinstance(v, list):
            lines.append(f"{k}: [{', '.join(str(x) for x in v)}]")
        elif isinstance(v, str):
            lines.append(f'{k}: "{v}"')
        else:
            lines.append(f"{k}: {v}")
    lines.append("---")
    p.write_text("\n".join(lines) + "\n" + body.strip() + "\n")
    written.append(p)


def links(names):
    return " · ".join(f"[[{n}]]" for n in names if n)


def year_note(y):
    return f"Crypto in {y}"


def month_note(ts):
    return f"Crypto in {MONTHS[ts.month - 1]} {ts.year}"


def coin_link(c):
    return f"[[{c}]]"


def agent_link(n):
    return f"[[{n} agent|{n}]]"


def tagent(n):
    return agent_link(n).replace("|", "\\|")


def tbl_esc(s):
    return s.replace("|", "\\|")


# ---------- data ----------
print("loading data")
COINLIST = sorted(p.stem for p in (ROOT / "data" / "history").glob("*.csv") if p.stem.isupper())
PX = {c: MK.load(c) for c in COINLIST}
for c, s in PX.items():
    PX[c] = s[s > 0]
CL = pd.DataFrame(PX)
RET = CL.pct_change(fill_method=None)
BTC, ETH = PX["BTC"], PX["ETH"]
MOOD = T.mood(pd.DataFrame({"BTC": BTC}))
DB = pd.concat([pd.read_parquet(p, columns=["agent", "coin", "overlay", "regime", "ret", "days", "open", "vol30", "entry"])
                for p in sorted((ROOT / "data" / "tradedb").glob("*.parquet"))], ignore_index=True)
DB = DB[~DB["open"]]
for col in ("agent", "coin", "overlay", "regime"):
    DB[col] = DB[col].astype(str)
DBS = json.loads((ROOT / "results" / "tradedb_summary.json").read_text())
RESEARCH = json.loads((ROOT / "results" / "agents_research.json").read_text())
print(f"{len(DB):,} completed trades")

# original agents' daily returns on BTC/ETH (for 'best agent of the year / cycle')
import tradedb as TD  # noqa: E402
pair = pd.DataFrame({"BTC": BTC, "ETH": ETH}).dropna(subset=["BTC"])
oc = TD.load_onchain()
oc = oc.reindex(pair.index) if oc is not None else None
AR = {}
for n, (fn, kw, fam, rule) in A.AGENTS.items():
    w = fn(pair, oc, **kw)
    if w is None:
        continue
    cols = ["BTC", "ETH"] if n == "ETH-BTC rotation" else ["BTC"]
    AR[n] = A.bt(w.reindex(pair.index).fillna(0.0)[cols], pair[cols].ffill())
AR = pd.DataFrame(AR)
AR["Twin Trend"] = A.bt(T.twin(pair.ffill()), pair[["BTC", "ETH"]].ffill())


def agent_period(n, a, b):
    r = AR[n][a:b]
    if len(r) < 20:
        return None
    return (1 + r).prod() - 1


def best_worst_coins(a, b, k=3, min_frac=0.8):
    sub = CL[a:b]
    if len(sub) < 2:
        return [], []
    ok = sub.notna().mean() >= min_frac
    first = sub.apply(lambda s: s.dropna().iloc[0] if s.notna().any() else np.nan)
    last = sub.apply(lambda s: s.dropna().iloc[-1] if s.notna().any() else np.nan)
    r = (last / first - 1)[ok].dropna().sort_values(ascending=False)
    return list(r.head(k).items()), list(r.tail(k).items())[::-1]


def max_drop(s):
    s = s.dropna()
    return float((s / s.cummax() - 1).min()) if len(s) else None


# event list: existing vault events + new knowledge events
OLD_EVENTS = [(pd.Timestamp(a), pd.Timestamp(min(b, "2026-12-31")), n) for a, b, n in MK.EVENTS]
NEW_EVENTS = [(pd.Timestamp(d), pd.Timestamp(d), n) for n, (d, *_r) in K.EVENTS.items()]
ALL_EVENTS = sorted(OLD_EVENTS + NEW_EVENTS)


def events_between(a, b):
    a, b = pd.Timestamp(a), pd.Timestamp(b)
    return [n for s, e, n in ALL_EVENTS if s <= b and e >= a]


# BTC cycles (phases of at least 60 days)
CYCLES = []
for kind, a, b, pa, pb in MK.regimes(BTC):
    if (b - a).days < 60:
        continue
    k = "bull" if kind.startswith("Bull") else "bear"
    span = f"{a.year}" if a.year == b.year else f"{a.year}-{str(b.year)}"
    name = f"BTC {k} market {span}"
    if any(c["name"] == name for c in CYCLES):
        name += f" ({MONTHS[a.month - 1][:3]})"
    CYCLES.append({"name": name, "kind": k, "start": a, "end": b, "pa": float(pa), "pb": float(pb), "current": "current" in kind})


def cycles_between(a, b):
    a, b = pd.Timestamp(a), pd.Timestamp(b)
    return [c["name"] for c in CYCLES if c["start"] <= b and c["end"] >= a]


# ---------- coins ----------
def coin_db(c):
    d = DB[DB.coin == c]
    if not len(d):
        return None
    g = d.groupby("agent").ret.agg(votes="size", win=lambda r: (r > 0).mean(), med="median")
    g = g[g.votes >= 100]
    reg = d.groupby("regime").ret.agg(votes="size", win=lambda r: (r > 0).mean(), med="median")
    return d, g.sort_values("win", ascending=False), reg


def coin_notes():
    corr = {}
    for c in COINLIST:
        if c == "BTC":
            continue
        rr = RET[[c, "BTC"]].dropna()
        corr[c] = (rr[c].corr(rr["BTC"]), rr[-365:][c].corr(rr[-365:]["BTC"]) if len(rr) > 300 else None)
    sector_members = {}
    for c in COINLIST:
        name, launched, sector, desc, rel = K.COINS[c]
        sector_members.setdefault(sector, []).append(c)
        s = PX[c]
        r = RET[c].dropna()
        ath_d = s.idxmax()
        dd_now = s.iloc[-1] / s.max() - 1
        vol = r.ewm(span=30).std().iloc[-1] * np.sqrt(365)
        dds = [d for d in MK.drawdowns(s, 0.5)]
        dds = sorted(dds, key=lambda d: d["depth"])[:4]
        years = sorted(set(s.index.year))
        yrows = []
        for y in years:
            ys = s[str(y)]
            if len(ys) < 20:
                continue
            prev = s[:f"{y - 1}-12-31"]
            base = prev.iloc[-1] if len(prev) else ys.iloc[0]
            yrows.append(f"| [[{year_note(y)}\\|{y}]] | {pc(ys.iloc[-1] / base - 1)} | {pc(max_drop(ys))} | {usd(ys.iloc[-1])} |")
        drows = []
        for d in dds:
            evs = events_between(d["peak"], d["bottom"])[:3]
            rec = d["recovered"].strftime("%Y-%m-%d") if d["recovered"] is not None else "not yet"
            drows.append(f"| {d['peak']:%Y-%m-%d} | {d['bottom']:%Y-%m-%d} | {pc(d['depth'])} | {rec} | {', '.join('[[' + e + ']]' for e in evs)} |")
        cdb = coin_db(c)
        dbtxt = ""
        if cdb is not None:
            d, g, reg = cdb
            best = g.head(4)
            worst = g.tail(3).iloc[::-1]
            rows = lambda x: "\n".join(f"| {tagent(n)} | {int(v.votes):,} | {v.win:.0%} | {pc(v.med, d=1)} |" for n, v in x.iterrows())
            regtxt = ", ".join(f"in [[{'Bull market' if k == 'bull' else 'Bear market'}|{k} markets]] {v.win:.0%} of {int(v.votes):,} trades won"
                               for k, v in reg.iterrows())
            dbtxt = f"""## In the trade database
{len(d):,} completed simulated trades on {c} across all agents and settings ([[Trade database]]). Overall {(d.ret > 0).mean():.0%} made money; {regtxt}.

Agents that won most often on {c} (at least 100 trades):
| Agent | Trades | Won | Median trade |
|---|---|---|---|
{rows(best)}

Agents that won least often:
| Agent | Trades | Won | Median trade |
|---|---|---|---|
{rows(worst)}
"""
        cr = corr.get(c)
        corrtxt = (f"- Daily moves vs [[BTC]]: correlation {cr[0]:.2f} over its whole history"
                   + (f", {cr[1]:.2f} over the last year" if cr[1] is not None else "") + " ([[Correlation]])\n") if cr else ""
        evs = [n for n, v in K.EVENTS.items() if c in v[1]] + [n for _, _, n in OLD_EVENTS if c in ("BTC", "ETH")]
        evs = list(dict.fromkeys(evs))
        same = [x for x in COINLIST if x != c and K.COINS[x][2] == sector]
        title = c if c not in ("BTC", "ETH") else name
        extra = f"\nMarket history and today's numbers: [[{c}]] · [[Market now]]\n" if c in ("BTC", "ETH") else ""
        write("Coins", title, {"type": "coin", "ticker": c, "name": name, "sector": sector, "launched": launched,
                                "data_from": f"{s.index[0]:%Y-%m-%d}", "all_time_high": round(float(s.max()), 6),
                                "ath_date": f"{ath_d:%Y-%m-%d}", "last_close": round(float(s.iloc[-1]), 6),
                                "below_ath": round(float(dd_now), 3), "corr_btc": round(float(cr[0]), 2) if cr else 1.0,
                                "tags": ["coin", sector.lower().replace(" ", "-")]},
              f"""# {name} ({c})

{desc}

- Sector: [[Sector - {sector}]] · Launched: {launched}
- Price data from {s.index[0]:%Y-%m-%d} ({len(s):,} days)
- All-time high {usd(s.max())} on {ath_d:%Y-%m-%d}; last close {usd(s.iloc[-1])} ({pc(dd_now)} from the high)
- Yearly volatility now {pc(vol, False)}; typical {pc(r.std() * np.sqrt(365), False)} ([[Volatility]])
{corrtxt}{extra}
## Biggest falls
| Peak | Bottom | Fall | Back to the high | Events |
|---|---|---|---|---|
{chr(10).join(drows) or '| | | none over 50% | | |'}

## Year by year
| Year | Return | Worst drop in year | Year-end |
|---|---|---|---|
{chr(10).join(yrows)}

{dbtxt}
## Links
Events: {links(evs) or 'none recorded'}
Same sector: {links(same) or 'none'}
Related: {links(rel)} · All coins: [[Coins]] · Lessons: [[Lesson - Altcoins fall harder]] · [[Lesson - Everything is correlated in a crash]]
""")
    # hub + sectors
    rows = []
    for c in COINLIST:
        s = PX[c]
        nm = c if c not in ("BTC", "ETH") else K.COINS[c][0]
        rows.append(f"| [[{nm}\\|{K.COINS[c][0]}]] | {c} | [[Sector - {K.COINS[c][2]}\\|{K.COINS[c][2]}]] | {s.index[0]:%Y} | {pc(s.iloc[-1] / s.max() - 1)} | "
                    f"{(corr[c][0] if c in corr else 1.0):.2f} |")
    write("Coins", "Coins", {"type": "index", "tags": ["hub", "coin"]}, f"""# Coins

All {len(COINLIST)} coins in the [[Trade database]], with price history since each one started trading. [[BTC]] and [[ETH]] are what the bot trades; the rest were used to test whether the agents' rules hold up on other coins.

| Coin | Ticker | Sector | Data from | From all-time high | Correlation with BTC |
|---|---|---|---|---|---|
{chr(10).join(rows)}

Sectors: {links('Sector - ' + s for s in sorted(sector_members))}
Lessons: [[Lesson - Altcoins fall harder]] · [[Lesson - Everything is correlated in a crash]] · [[Survivorship bias]]
""")
    for sec, mem in sector_members.items():
        write("Coins", f"Sector - {sec}", {"type": "sector", "tags": ["sector", "coin"]}, f"""# Sector - {sec}

{K.SECTORS[sec]}

Coins: {', '.join(('[[' + (K.COINS[c][0] if c in ('BTC', 'ETH') else c) + ']]') for c in mem)}

All coins: [[Coins]] · [[Layer 1 blockchains]] · [[Correlation]]
""")
    return corr


# ---------- years and months ----------
def year_notes():
    first_y, last_y = BTC.index[0].year, BTC.index[-1].year
    for y in range(first_y, last_y + 1):
        a, b = pd.Timestamp(f"{y}-01-01"), min(pd.Timestamp(f"{y}-12-31"), BTC.index[-1])
        bs = BTC[a:b]
        prev = BTC[:a - pd.Timedelta(days=1)]
        base = prev.iloc[-1] if len(prev) else bs.iloc[0]
        es = ETH[a:b].dropna()
        eprev = ETH[:a - pd.Timedelta(days=1)].dropna()
        eth_r = (es.iloc[-1] / (eprev.iloc[-1] if len(eprev) else es.iloc[0]) - 1) if len(es) > 20 else None
        md = MOOD[a:b].value_counts(normalize=True)
        best, worst = best_worst_coins(a, b)
        ag = {n: agent_period(n, f"{y}-01-01", f"{y}-12-31") for n in AR.columns}
        ag = {n: v for n, v in ag.items() if v is not None and AR[n][a:b].ne(0).any()}
        top = sorted(ag.items(), key=lambda kv: -kv[1])
        hv = [n for n in ("First halving (2012)", "Second halving (2016)", "Third halving (2020)", "Fourth halving (2024)") if K.EVENTS[n][0][:4] == str(y)]
        ms = sorted(set(bs.index.to_period("M")))
        mlinks = " · ".join(f"[[{month_note(m.to_timestamp())}\\|{MONTHS[m.month - 1][:3]}]]" for m in ms)
        twin = ag.get("Twin Trend")
        write("Years", year_note(y), {"type": "year", "year": y, "btc_return": round(float(bs.iloc[-1] / base - 1), 4),
                                      "btc_worst_drop": round(max_drop(bs), 4), "tags": ["year", "market"]},
              f"""# Crypto in {y}

- [[BTC]]: {pc(bs.iloc[-1] / base - 1)} ({usd(base)} → {usd(bs.iloc[-1])}), high {usd(bs.max())}, low {usd(bs.min())}, worst drop inside the year {pc(max_drop(bs))}
- [[ETH]]: {pc(eth_r) if eth_r is not None else 'not trading yet'}
- Market mood ([[Market regime]]): bull {md.get('bull', 0):.0%} of days, bear {md.get('bear', 0):.0%}, sideways {md.get('sideways', 0):.0%}
{('- Halving: ' + links(hv)) if hv else ''}
## Best and worst coins
Best: {', '.join(f'{coin_link(c)} {pc(v)}' for c, v in best) or 'only BTC traded'}
Worst: {', '.join(f'{coin_link(c)} {pc(v)}' for c, v in worst) or 'n/a'}

## Agents this year (rules replayed on BTC, after costs)
{('- [[Twin Trend]]: ' + pc(twin)) if twin is not None else ''}
- Best: {', '.join(f'{agent_link(n)} {pc(v)}' for n, v in top[:3] if n != 'Twin Trend')}
- Worst: {', '.join(f'{agent_link(n)} {pc(v)}' for n, v in top[::-1][:3] if n != 'Twin Trend')}

## What happened
Events: {links(events_between(a, b)) or 'no major event recorded'}
Cycles: {links(cycles_between(a, b))}

Months: {mlinks}

{'← [[' + year_note(y - 1) + ']]' if y > first_y else ''} · [[Years]] · {'[[' + year_note(y + 1) + ']] →' if y < last_y else ''}
""")
    write("Years", "Years", {"type": "index", "tags": ["hub", "year"]}, "# Years\n\nOne note per year of crypto history, each with its months, events, cycles, best coins and best agents.\n\n"
          + "\n".join(f"- [[{year_note(y)}]]" for y in range(first_y, last_y + 1)) + "\n\nSee also: [[Market cycles]] · [[Market events]] · [[Seasonality]]\n")

    months = sorted(set(BTC.index.to_period("M")))
    for i, m in enumerate(months):
        a, b = m.to_timestamp(), m.to_timestamp(how="end").normalize()
        bs = BTC[a:b]
        prev = BTC[:a - pd.Timedelta(days=1)]
        base = prev.iloc[-1] if len(prev) else bs.iloc[0]
        es = ETH[a:b].dropna()
        ep = ETH[:a - pd.Timedelta(days=1)].dropna()
        er = (es.iloc[-1] / ep.iloc[-1] - 1) if len(es) and len(ep) else None
        best, worst = best_worst_coins(a, b, 2, 0.9)
        md = MOOD[a:b]
        tw = (1 + AR["Twin Trend"][a:b]).prod() - 1
        prv = f"[[{month_note(months[i - 1].to_timestamp())}]]" if i else ""
        nxt = f"[[{month_note(months[i + 1].to_timestamp())}]]" if i + 1 < len(months) else ""
        evs = events_between(a, b)
        cyc = cycles_between(a, b)
        write("Months", month_note(a), {"type": "month", "month": f"{a:%Y-%m}", "btc_return": round(float(bs.iloc[-1] / base - 1), 4),
                                        "mood_end": md.iloc[-1], "tags": ["month", "market"]},
              f"""# Crypto in {MONTHS[m.month - 1]} {m.year}

- [[BTC]] {pc(bs.iloc[-1] / base - 1)} to {usd(bs.iloc[-1])} (range {usd(bs.min())} to {usd(bs.max())}, worst drop {pc(max_drop(bs))})
- [[ETH]] {pc(er) if er is not None else 'not trading yet'}
- [[Twin Trend]] (replayed): {pc(tw, d=1)}
- Mood at month end: [[{ {'bull': 'Bull market', 'bear': 'Bear market', 'sideways': 'Sideways market'}[md.iloc[-1]] }|{md.iloc[-1]}]]
{('- Best coins: ' + ', '.join(f'{coin_link(c)} {pc(v)}' for c, v in best)) if best else ''}
{('- Worst coins: ' + ', '.join(f'{coin_link(c)} {pc(v)}' for c, v in worst)) if worst else ''}
{('- Events: ' + links(evs)) if evs else ''}
{('- Cycle: ' + links(cyc)) if cyc else ''}

{prv} ← [[{year_note(m.year)}]] → {nxt}
""")


# ---------- cycles ----------
def cycle_notes():
    rows = []
    for i, c in enumerate(CYCLES):
        a, b = c["start"], c["end"]
        best, worst = best_worst_coins(a, b, 3, 0.9)
        ag = {n: agent_period(n, a, b) for n in AR.columns}
        ag = sorted(((n, v) for n, v in ag.items() if v is not None), key=lambda kv: -kv[1])
        es = ETH[a:b].dropna()
        twin = dict(ag).get("Twin Trend")
        hold = c["pb"] / c["pa"] - 1
        prv = f"← [[{CYCLES[i - 1]['name']}]]" if i else ""
        nxt = f"[[{CYCLES[i + 1]['name']}]] →" if i + 1 < len(CYCLES) else ""
        concept = "Bull market" if c["kind"] == "bull" else "Bear market"
        yrs = sorted(set(range(a.year, b.year + 1)))
        write("Cycles", c["name"], {"type": "cycle", "kind": c["kind"], "start": f"{a:%Y-%m-%d}", "end": f"{b:%Y-%m-%d}",
                                    "btc_move": round(hold, 3), "days": (b - a).days, "tags": ["cycle", c["kind"]]},
              f"""# {c['name']}{' (still going)' if c['current'] else ''}

A [[{concept}]] in [[BTC]]: from {'a low' if c['kind'] == 'bull' else 'a high'} of {usd(c['pa'])} on {a:%Y-%m-%d} to {'a high' if c['kind'] == 'bull' else 'a low'} of {usd(c['pb'])} on {b:%Y-%m-%d}{' (latest close)' if c['current'] else ''}: **{pc(hold)}** in {(b - a).days} days.
{f'- [[ETH]] over the same dates: {pc(es.iloc[-1] / es.iloc[0] - 1)}' if len(es) > 20 else ''}

## How the agents did (rules replayed after costs)
- [[Twin Trend]]: {pc(twin)} vs holding BTC {pc(hold)}
- Best: {', '.join(f'{agent_link(n)} {pc(v)}' for n, v in ag[:4] if n != 'Twin Trend')}
- Worst: {', '.join(f'{agent_link(n)} {pc(v)}' for n, v in ag[::-1][:3] if n != 'Twin Trend')}

## Coins
Best: {', '.join(f'{coin_link(x)} {pc(v)}' for x, v in best) or 'only BTC traded'}
Worst: {', '.join(f'{coin_link(x)} {pc(v)}' for x, v in worst) or 'n/a'}

Events: {links(events_between(a, b)) or 'none recorded'}
Years: {links(year_note(y) for y in yrs)}

{prv} · [[Market cycles]] · {nxt}
""")
        rows.append(f"| [[{c['name']}]] | {a:%Y-%m-%d} | {b:%Y-%m-%d} | {(b - a).days:,} | {pc(hold)} | {pc(twin)} |")
    write("Cycles", "Market cycles", {"type": "index", "tags": ["hub", "cycle"]}, f"""# Market cycles

Every [[BTC]] [[Bull market]] (a rise of 100%+ from a low) and [[Bear market]] (a fall of 50%+ from a high) lasting at least 60 days, with what [[Twin Trend]] would have done over the same dates.

| Cycle | From | To | Days | BTC | Twin Trend |
|---|---|---|---|---|---|
{chr(10).join(rows)}

Twin Trend usually gives up part of each bull run (it waits for the trend to show) and loses far less in bears: that trade-off is the whole strategy ([[Lesson - Holding wins on return, not on risk]]).

See also: [[Bull and bear markets]] · [[Years]] · [[Market regime]] · [[Halving history]]
""")


# ---------- events ----------
def event_notes():
    for n, (d, coins, text, rel) in K.EVENTS.items():
        t = pd.Timestamp(d)
        react = ""
        if t >= BTC.index[0]:
            p0 = BTC.asof(t)
            after = {k: BTC[t + pd.Timedelta(days=k):].iloc[0] / p0 - 1 for k in (7, 30, 90) if t + pd.Timedelta(days=k) <= BTC.index[-1]}
            react = (f"\n## What BTC did next\nBTC closed at {usd(p0)} that day. " +
                     ", ".join(f"{k} days later: {pc(v)}" for k, v in after.items()) +
                     f". Market mood that day: {MOOD.asof(t)}.\n")
        cyc = cycles_between(t, t)
        write("Events", n, {"type": "event", "date": d, "tags": ["event"] + [c.lower() for c in coins]},
              f"""# {n}

**When:** {d}

{text}
{react}
Coins: {links(c if c not in ('BTC', 'ETH') or True else c for c in coins)}
Time: {f'[[{year_note(t.year)}]] · [[{month_note(t)}]]' if t >= BTC.index[0] else 'before the price data starts'}{(' · Cycle: ' + links(cyc)) if cyc else ''}
Related: {links(rel)} · All events: [[Market events]]
""")
    rows = "\n".join(f"- {s:%Y-%m-%d}: [[{n}]]" for s, e, n in ALL_EVENTS)
    write("Events", "Market events", {"type": "event", "tags": ["hub", "event"]}, f"""# Market events

Big moments in crypto history, oldest first. Each note gives the background and, where there is price data, what [[BTC]] did over the next 7, 30 and 90 days.

{rows}

See also: [[Market cycles]] · [[Years]] · [[Crashes and recoveries]] · [[Lesson - Events are shocks, trends are the story]]
""")


# ---------- knowledge ----------
def knowledge_notes():
    kinds = {}
    for n, (kind, text, rel) in K.WHO.items():
        kinds.setdefault(kind, []).append(n)
        evs = [e for e, v in K.EVENTS.items() if f"[[{n}" in v[2] or n in v[3]]
        write("Who", n, {"type": "who", "kind": kind, "tags": ["who", kind.lower().replace(" ", "-")]},
              f"# {n}\n\n*{kind}*\n\n{text}\n\nEvents: {links(evs) or 'none'}\nRelated: {links(rel)} · [[Who's who]]\n")
    write("Who", "Who's who", {"type": "index", "tags": ["hub", "who"]}, "# Who's who\n\nPeople, companies, exchanges, regulators and data sources that matter for the bot.\n\n"
          + "\n".join(f"## {k}\n" + "\n".join(f"- [[{n}]]" for n in v) + "\n" for k, v in kinds.items()) + "\nSee also: [[Data sources]] · [[Market events]]\n")
    write("Who", "Data sources", {"type": "index", "tags": ["hub", "data"]}, """# Data sources

Where every number in this vault and on the website comes from.

- [[Coin Metrics]]: BTC and ETH prices since 2010, and all [[On-chain data]] (fetched on GitHub's servers)
- [[Yahoo Finance]]: daily prices for the other coins, and recent days for all
- [[Coinbase]]: live prices on the website and the 4-hour price history
- [[alternative.me]]: the [[Fear and Greed index]]
- [[Deribit]] and [[Kraken]]: [[Funding rates]]
- [[Alpaca]]: the live paper account's own numbers

Known problems are in [[Data risk]].
""")
    for n, (text, used, rel) in K.INDICATORS.items():
        ag = [u for u in used if u in A.AGENTS]
        write("Indicators", n, {"type": "indicator", "tags": ["indicator"]},
              f"# {n}\n\n{text}\n\nUsed by: {', '.join(agent_link(u) for u in ag) + (' · [[Twin Trend]]' if 'Twin Trend' in used else '') or 'none of the agents directly'}"
              f"\nStrategy notes: {links(u for u in ag)}\nRelated: {links(rel)} · [[Indicators]]\n")
    write("Indicators", "Indicators", {"type": "index", "tags": ["hub", "indicator"]}, "# Indicators\n\nThe measurements and settings the agents use to decide.\n\n"
          + "\n".join(f"- [[{n}]]" for n in K.INDICATORS) + "\n\nSee also: [[Concepts]] · [[Agent leaderboard]] · [[Parameter sensitivity]]\n")
    for n, spec in K.CONCEPTS.items():
        if n == "Coins":
            continue
        text, *rel = re.split(r"\|(?![^\[]*\]\])", spec)
        write("Concepts", n, {"type": "concept", "tags": ["concept"]}, f"# {n}\n\n{text}\n\nRelated: {links(rel)} · [[Concepts]]\n")
    for n, spec in K.RISKS.items():
        text, *rel = re.split(r"\|(?![^\[]*\]\])", spec)
        write("Risks", n, {"type": "risk", "tags": ["risk"]}, f"# {n}\n\n{text}\n\nRelated: {links(rel)} · [[Risks]] · [[Risk management]]\n")
    write("Risks", "Risks", {"type": "index", "tags": ["hub", "risk"]}, "# Risks\n\nWhat can go wrong beyond prices moving the wrong way.\n\n"
          + "\n".join(f"- [[{n}]]" for n in K.RISKS) + "\n\nSee also: [[Risk management]] · [[Limits]] · [[Tail risk]] · [[Drawdown]]\n")


# ---------- trade database findings ----------
def findings_notes():
    ag_names = [n for n in A.AGENTS if n in DBS["agents"]]
    rows_bull, rows_bear = [], []
    for n in ag_names:
        s = DBS["agents"][n]
        d = DB[DB.agent == n]
        byc = d.groupby("coin").ret.agg(votes="size", win=lambda r: (r > 0).mean(), med="median")
        byc = byc[byc.votes >= 50].sort_values("win", ascending=False)
        cr = d.groupby(["coin", "regime"]).ret.agg(votes="size", win=lambda r: (r > 0).mean()).reset_index()
        cr = cr[cr.votes >= 30]
        ctab = ""
        for coin in byc.index[:8].tolist() + [x for x in byc.index[-3:] if x not in byc.index[:8]]:
            bull = cr[(cr.coin == coin) & (cr.regime == "bull")]
            bear = cr[(cr.coin == coin) & (cr.regime == "bear")]
            v = byc.loc[coin]
            ctab += (f"| {coin_link(coin) if coin != 'ETH/BTC' else 'ETH/BTC pair'} | {int(v.votes):,} | {v.win:.0%} | {pc(v.med, d=1)} | "
                     f"{(f'{bull.win.iloc[0]:.0%}' if len(bull) else 'n/a')} | {(f'{bear.win.iloc[0]:.0%}' if len(bear) else 'n/a')} |\n")
        rg = s.get("by_regime", {})
        vol = s.get("by_vol", {})
        ov = s.get("by_overlay", {})
        best_set = s.get("best_settings") or []
        if isinstance(best_set, dict):
            best_set = [best_set]
        bstxt = "\n".join(f"- {tbl_esc(str(b.get('settings', '')))} with {b.get('overlay', '')}: {int(b.get('votes', 0)):,} trades, {pc(b.get('win_rate'), False)} won"
                          for b in best_set[:3] if isinstance(b, dict))
        fam = A.AGENTS[n][2]
        inds = [i for i, v in K.INDICATORS.items() if n in v[1]]
        bull, bear = rg.get("bull", {}), rg.get("bear", {})
        rows_bull.append((n, bull.get("votes", 0), bull.get("win_rate"), bull.get("median")))
        rows_bear.append((n, bear.get("votes", 0), bear.get("win_rate"), bear.get("median")))
        write("Findings", f"Findings - {n}", {"type": "finding", "agent": n, "db_trades": s["all"]["votes"],
                                                "win_bull": round(bull.get("win_rate") or 0, 3), "win_bear": round(bear.get("win_rate") or 0, 3),
                                                "tags": ["finding", fam.lower().replace(" ", "-")]},
              f"""# Findings - {n}

What the [[Trade database]] says about {agent_link(n)} ([[{n}]] in the shootout), across all its settings, add-ons and coins.

- {s['all']['votes']:,} completed trades; {pc(s['all']['win_rate'], False)} made money; median trade {pc(s['all']['median'], d=1)}, median hold {s['all']['median_days']:.0f} days
- [[Findings - Bull markets|Bull markets]]: {pc(bull.get('win_rate'), False)} won (median {pc(bull.get('median'), d=1)}); [[Findings - Bear markets|bear markets]]: {pc(bear.get('win_rate'), False)} won (median {pc(bear.get('median'), d=1)})
- By [[Volatility]]: {', '.join(f"{k} {pc(v.get('win_rate'), False)}" for k, v in vol.items())} won ([[Findings - Calm and wild markets]])
- By add-on ([[Overlay (add-on)]]): {', '.join(f"{k} {pc(v.get('win_rate'), False)}" for k, v in ov.items())} won

## By coin
| Coin | Trades | Won | Median trade | Won in bull | Won in bear |
|---|---|---|---|---|---|
{ctab}
{('## Best settings (at least 100 trades)' + chr(10) + bstxt) if bstxt else ''}

Indicators: {links(inds) or 'see the strategy note'} · Family: [[{STRAT_FAMILY.get(fam, 'Concepts')}]]
All findings: [[Findings]] · [[Smarter agents]]
""")

    def regime_tbl(rows):
        rows = sorted(rows, key=lambda r: -(r[2] or 0))
        return "\n".join(f"| {tagent(n)} | {v:,} | {pc(w, False)} | {pc(m, d=1)} | [[Findings - {n}\\|details]] |" for n, v, w, m in rows)
    avg = lambda rows: np.average([r[2] or 0 for r in rows], weights=[r[1] or 0 for r in rows])
    for name, rows, concept in (("Findings - Bull markets", rows_bull, "Bull market"), ("Findings - Bear markets", rows_bear, "Bear market")):
        write("Findings", name, {"type": "finding", "tags": ["finding", "regime"]}, f"""# {name}

Every agent's simulated trades that started in a [[{concept}]] (BTC more than 100% above its last low, or more than 50% below its last high), all coins and settings. Across all agents, {avg(rows):.0%} of these trades made money (bull: {avg(rows_bull):.0%}, bear: {avg(rows_bear):.0%}).

| Agent | Trades | Won | Median trade | |
|---|---|---|---|---|
{regime_tbl(rows)}

See also: [[Market cycles]] · [[Market regime]] · [[Lesson - Bear markets are where rules earn their keep]] · [[Findings]]
""")
    vrows = []
    for n in ag_names:
        v = DBS["agents"][n].get("by_vol", {})
        vrows.append(f"| {tagent(n)} | " + " | ".join(pc(v.get(k, {}).get("win_rate"), False) for k in ("calm", "normal", "wild")) + " |")
    write("Findings", "Findings - Calm and wild markets", {"type": "finding", "tags": ["finding", "volatility"]}, f"""# Findings - Calm and wild markets

Share of each agent's trades that made money, by how wild the market was when the trade started (BTC 30-day [[Realized volatility]]: calm, normal or wild).

| Agent | Calm | Normal | Wild |
|---|---|---|---|
{chr(10).join(vrows)}

See also: [[Volatility history]] · [[Lesson - Calm markets were better to hold]] · [[Volatility target]] · [[Findings]]
""")
    # coins ranked by trend agents
    trend = [n for n, v in A.AGENTS.items() if v[2] == "Trend"]
    d = DB[DB.agent.isin(trend) & (DB.coin != "ETH/BTC")]
    g = d.groupby("coin").ret.agg(votes="size", win=lambda r: (r > 0).mean(), med="median", mean="mean").sort_values("mean", ascending=False)
    crow = "\n".join(f"| {coin_link(c)} | {int(v.votes):,} | {v.win:.0%} | {pc(v.med, d=1)} | {pc(v['mean'], d=1)} |" for c, v in g.iterrows())
    write("Findings", "Findings - Trend following by coin", {"type": "finding", "tags": ["finding", "coin"]}, f"""# Findings - Trend following by coin

All trades of the 7 trend agents, every setting, by coin, sorted by average trade. Trend trades usually lose small and win big, so the median is often slightly negative while the average is positive.

| Coin | Trades | Won | Median trade | Average trade |
|---|---|---|---|---|
{crow}

See also: [[Trend following]] · [[Coins]] · [[Lesson - Trend following works in crypto]] · [[Findings]]
""")
    write("Findings", "Findings", {"type": "index", "tags": ["hub", "finding"]}, "# Findings\n\nWhat the 1.24 million trades in the [[Trade database]] say, by agent, market mood, volatility and coin.\n\n"
          + "- [[Findings - Bull markets]] · [[Findings - Bear markets]] · [[Findings - Calm and wild markets]] · [[Findings - Trend following by coin]]\n\n## By agent\n"
          + "\n".join(f"- [[Findings - {n}]]" for n in ag_names) + "\n\nSee also: [[Smarter agents]] · [[Agent leaderboard]] · [[Base rate]]\n")
    return avg(rows_bull), avg(rows_bear)


def lessons(corr, wb, wr):
    cs = [v[0] for v in corr.values() if v[0] is not None and np.isfinite(v[0])]
    falls = {c: max_drop(PX[c]) for c in COINLIST}
    alts = [falls[c] for c in COINLIST if c not in ("BTC",)]
    extra = {
        "Lesson - Everything is correlated in a crash": f"\n\nMeasured: the average coin's daily correlation with BTC is {np.mean(cs):.2f} (1.0 would mean identical moves).",
        "Lesson - Altcoins fall harder": f"\n\nMeasured: BTC's worst fall in the data is {pc(falls['BTC'])}; the median coin's worst fall is {pc(float(np.median(alts)))}, and {sum(1 for c in COINLIST if PX[c].iloc[-1] < 0.2 * PX[c].max())} of {len(COINLIST)} coins are more than 80% below their high today.",
        "Lesson - Bear markets are where rules earn their keep": f"\n\nMeasured: {wb:.0%} of all agents' trades started in bull markets made money, against {wr:.0%} in bear markets.",
    }
    for n, spec in K.LESSONS.items():
        text, *rel = re.split(r"\|(?![^\[]*\]\])", spec)
        write("Lessons", n, {"type": "lesson", "tags": ["lesson"]}, f"# {n}\n\n{text}{extra.get(n, '')}\n\nRelated: {links(rel)} · All lessons: [[Lessons learned]]\n")


# ---------- hubs and existing notes ----------
def patch(path, marker, line):
    p = V / path
    if not p.exists():
        return
    s = p.read_text()
    if marker in s:
        return
    p.write_text(s.rstrip() + "\n\n" + line + "\n")


def hubs():
    concepts_extra = [n for n in K.CONCEPTS if n != "Coins"]
    patch("Concepts/Concepts.md", "<!-- web -->", "<!-- web -->\n## More concepts\n" + " · ".join(f"[[{n}]]" for n in concepts_extra)
          + "\n\nAlso: [[Indicators]] · [[Risks]] · [[Coins]] · [[Who's who]]")
    patch("Lessons/Lessons learned.md", "<!-- web -->", "<!-- web -->\n" + "\n".join(f"- [[{n}]]" for n in K.LESSONS))
    patch("Home.md", "<!-- web -->", """<!-- web -->
## The big web
- [[Coins]]: all 30 coins, their history and how every agent did on each
- [[Years]] and their months: what happened, which coins and agents won
- [[Market cycles]]: every BTC bull and bear market since 2010
- [[Market events]]: hacks, crashes, bans, ETFs, halvings
- [[Findings]]: what the trade database says per agent, mood and coin
- [[Indicators]], [[Risks]], [[Who's who]], [[Data sources]]""")
    for n in A.AGENTS:
        inds = [i for i, v in K.INDICATORS.items() if n in v[1]]
        patch(f"Strategies/Shootout/{n}.md", "<!-- web -->", f"<!-- web -->\nDatabase: [[Findings - {n}]]" + (f" · Indicators: {links(inds)}" if inds else ""))
    for c in ("BTC", "ETH"):
        patch(f"Market/{c}.md", "<!-- web -->", f"<!-- web -->\nProfile: [[{K.COINS[c][0]}]] · All coins: [[Coins]] · [[Market cycles]] · [[Years]]")
    for c in ("Bull market", "Bear market"):
        patch(f"Concepts/{c}.md", "<!-- web -->", f"<!-- web -->\nEvery one since 2010: [[Market cycles]] · Trade database: [[Findings - {c}s]]")
    g = V / ".obsidian" / "graph.json"
    j = json.loads(g.read_text())
    have = {x["query"] for x in j["colorGroups"]}
    for q, rgb in (("path:Coins", 16766720), ("path:Years OR path:Months", 7829503), ("path:Cycles", 13382451),
                   ("path:Findings", 3329330), ("path:Indicators", 11393254), ("path:Who", 16737095), ("path:Risks", 14423100)):
        if q not in have:
            j["colorGroups"].insert(0, {"query": q, "color": {"a": 1, "rgb": rgb}})
    g.write_text(json.dumps(j, indent=2))


def check_links():
    names = {p.stem for p in V.rglob("*.md")} | {p.stem for p in V.rglob("*.base")}
    bad = {}
    for p in written:
        for m in re.findall(r"\[\[([^\]|#\\]+)", p.read_text()):
            if m not in names:
                bad.setdefault(m, []).append(p.stem)
    return bad


if __name__ == "__main__":
    corr = coin_notes(); print("coins")
    year_notes(); print("years/months")
    cycle_notes(); print("cycles")
    event_notes(); print("events")
    knowledge_notes(); print("knowledge")
    wb, wr = findings_notes(); print("findings")
    lessons(corr, wb, wr)
    hubs()
    bad = check_links()
    print(f"{len(written)} notes written; {len(bad)} unresolved link targets")
    for k, v in sorted(bad.items()):
        print(f"  [[{k}]] <- {v[:3]}")
