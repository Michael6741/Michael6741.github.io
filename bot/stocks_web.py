"""Grow the stock half of the Obsidian brain: S&P 500 sectors, major companies, US market events since
2006, bull and bear markets, rates and recessions, people and institutions, strategy concepts, findings
measured from 20 years of stock prices, and cross-agent patterns from the crypto trade database.

Every number is measured from data/stocks (and data/history, data/tradedb); background facts come from
bot/stocks_knowledge.py. Notes are regenerated in full on each run (safe to re-run). It also keeps a
small linked block (<!-- stockweb -->) in notes other scripts own (Home, Stock brain, stock agents,
stock years), so run it after bot/stocks_daily.py. stocks_daily.py calls it after each new close.

Run:  python3 bot/stocks_web.py
"""
import json
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import stocks_engine as E  # noqa: E402
import stocks_knowledge as K  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
V = ROOT / "vault"
S = V / "Stocks"
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
FUNDS = {"SPY": "S&P 500", "QQQ": "Nasdaq-100", "IWM": "Small caps", "EFA": "International stocks", "EEM": "Emerging markets",
         "TLT": "Treasury bonds", "IEF": "Treasury bonds", "SHY": "Treasury bonds", "AGG": "Treasury bonds", "GLD": "Gold",
         "BIL": "T-bills", "VNQ": "Real estate investment trusts", "DBC": "Commodities"}
FUND_DESC = {"SPY": "S&P 500", "QQQ": "Nasdaq-100", "IWM": "Russell 2000 small caps", "EFA": "developed markets outside the US",
             "EEM": "emerging markets", "AGG": "all US investment-grade bonds", "IEF": "7-10 year Treasuries", "TLT": "20+ year Treasuries",
             "SHY": "1-3 year Treasuries", "GLD": "gold", "BIL": "1-3 month T-bills (cash)", "VNQ": "US REITs", "DBC": "a commodity basket",
             "XLB": "materials", "XLE": "energy", "XLF": "financials", "XLI": "industrials", "XLK": "technology", "XLP": "consumer staples",
             "XLU": "utilities", "XLV": "health care", "XLY": "consumer discretionary"}
written = []


# ---------------------------------------------------------------- helpers
def pc(x, d=0, signed=True):
    if x is None or not np.isfinite(x):
        return "n/a"
    return f"{x:+.{d}%}" if signed else f"{x:.{d}%}"


def fm(**kw):
    out = ["---"]
    for k, v in kw.items():
        if isinstance(v, list):
            out.append(f"{k}: [{', '.join(str(x) for x in v)}]")
        elif isinstance(v, str):
            out.append(f"{k}: {json.dumps(v)}")
        else:
            out.append(f"{k}: {v}")
    return "\n".join(out) + "\n---\n"


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    text = text.strip() + "\n"
    if not path.exists() or path.read_text(encoding="utf-8") != text:
        path.write_text(text, encoding="utf-8")
    written.append(path)


def note(folder, name, meta, body):
    write(folder / f"{name}.md", fm(**meta) + body)


def L(name, label=None, table=False):
    if label and label != name:
        bar = "\\|" if table else "|"
        return f"[[{name}{bar}{label}]]"
    return f"[[{name}]]"


def links(names):
    return " · ".join(L(n) for n in names)


def agent(n, table=False):
    return L(f"{n} (stock agent)", n, table)


def year_link(y, table=False):
    if not (S / "Years" / f"Stocks in {y}.md").exists():
        return str(y)
    return L(f"Stocks in {y}", str(y), table)


def crypto_month(ts):
    n = f"Crypto in {MONTHS[ts.month - 1]} {ts.year}"
    return n if (V / "Months" / f"{n}.md").exists() else None


def stats(p):
    """Price series -> dict of measured stats."""
    p = p.dropna()
    if len(p) < 60:
        return None
    r = p.pct_change().dropna()
    yrs = (p.index[-1] - p.index[0]).days / 365.25
    cagr = (p.iloc[-1] / p.iloc[0]) ** (1 / yrs) - 1
    dd = p / p.cummax() - 1
    low = dd.idxmin()
    peak = p.loc[:low].idxmax()
    rec = p.loc[low:][p.loc[low:] >= p.loc[peak]]
    vol = r.std() * np.sqrt(252)
    return {"start": p.index[0], "end": p.index[-1], "cagr": cagr, "total": p.iloc[-1] / p.iloc[0] - 1, "vol": vol,
            "sharpe": r.mean() / r.std() * np.sqrt(252) if r.std() > 0 else np.nan, "dd": dd.min(), "dd_peak": peak, "dd_low": low,
            "dd_back": rec.index[0] if len(rec) else None}


def yearly(p):
    p = p.dropna()
    ye = p.groupby(p.index.year).last()
    first = p.iloc[0]
    out = {}
    prev = None
    for y, v in ye.items():
        base = prev if prev is not None else first
        out[int(y)] = v / base - 1
        prev = v
    return out


def window(p, a, b):
    """Return of p from the close before a to the close at/before b."""
    p = p.dropna()
    a, b = pd.Timestamp(a), pd.Timestamp(b)
    before = p.loc[:a - pd.Timedelta(days=1)]
    upto = p.loc[:b]
    if before.empty or upto.empty or upto.index[-1] < a:
        return np.nan
    return upto.iloc[-1] / before.iloc[-1] - 1


def ddate(t):
    return f"{MONTHS[t.month - 1][:3]} {t.day}, {t.year}"


# ---------------------------------------------------------------- data
PX = E.load_prices()
R = PX.pct_change(fill_method=None).clip(-0.95, 3)
SPY = PX["SPY"].dropna()
SPYR = SPY.pct_change().dropna()
LAST = PX.index[-1]
YEARS = list(range(2005, LAST.year + 1))
MEM = pd.read_parquet(ROOT / "data" / "stocks" / "sp500_members.parquet")
MEM["date"] = pd.to_datetime(MEM["date"])
MEM["set"] = MEM["tickers"].str.split(",").apply(set)
BTC = pd.read_csv(ROOT / "data" / "history" / "BTC.csv", parse_dates=["date"]).set_index("date")["close"]

CO_NAME = {t: v[0] for t, v in K.COMPANIES.items()}
SECTOR_OF = {t: v[1] for t, v in K.COMPANIES.items()}
FUND_SECTOR = {v[0]: k for k, v in K.SECTORS.items() if v[0]}


def fix_text(s):
    """Knowledge text may link companies by ticker: [[NVDA|Nvidia]] -> [[Nvidia|Nvidia]]."""
    def sub(m):
        tgt, rest = m.group(1), m.group(2) or ""
        return f"[[{CO_NAME.get(tgt, tgt)}{rest}]]"
    return re.sub(r"\[\[([^\]|#\\]+)((?:\\?\|)[^\]]*)?\]\]", sub, s)


def rel(names):
    return [CO_NAME.get(n, n) for n in names]


def co(t, table=False):
    return L(CO_NAME[t], f"{CO_NAME[t].split(' (')[0]}", table) if t in CO_NAME else t


def tenure(t):
    """First and last month-end the ticker was in the S&P 500 list (since 2005)."""
    hit = MEM[MEM["set"].apply(lambda s: t in s)]
    if hit.empty:
        return None, None
    last = hit["date"].iloc[-1]
    return hit["date"].iloc[0], (None if last == MEM["date"].iloc[-1] else last)


# ---------------------------------------------------------------- cycles (20% rule on the S&P 500)
def find_cycles(p, thr=0.2):
    p = p.dropna()
    pts, mode = [], "up"
    hi_i = lo_i = p.index[0]
    for t, v in p.items():
        if mode == "up":
            if v > p[hi_i]:
                hi_i = t
            elif v <= p[hi_i] * (1 - thr):
                pts.append(("peak", hi_i)); mode = "down"; lo_i = t
        else:
            if v < p[lo_i]:
                lo_i = t
            elif v >= p[lo_i] * (1 + thr):
                pts.append(("trough", lo_i)); mode = "up"; hi_i = t
    out = []
    prev = ("trough", p.index[0])
    for kind, t in pts:
        out.append(("bull" if kind == "peak" else "bear", prev[1], t))
        prev = (kind, t)
    out.append(("bull" if mode == "up" else "bear", prev[1], p.index[-1]))
    return out


def merge_bears(legs, p):
    """Count a failed rally inside a bear market as part of it (2008-2009 was one bear market): a bull leg that
    never got back to the bear's starting high, followed by a fall to a new low, is folded in."""
    legs = list(legs)
    i = 1
    while i + 1 < len(legs):
        (k0, a0, b0), (k1, a1, b1), (k2, a2, b2) = legs[i - 1], legs[i], legs[i + 1]
        if k0 == "bear" and k1 == "bull" and k2 == "bear" and p[b1] < p[a0] and p[b2] < p[b0]:
            legs[i - 1:i + 2] = [("bear", a0, b2)]
        else:
            i += 1
    return legs


CYC = []
for kind, a, b in merge_bears(find_cycles(SPY), SPY):
    name = f"S&P 500 {kind} market " + (f"since {a.year}" if b == LAST else f"{a.year}" + (f"-{b.year}" if b.year != a.year else ""))
    CYC.append({"kind": kind, "a": a, "b": b, "name": name, "ongoing": b == LAST, "move": SPY[b] / SPY[a] - 1})
CYC[0]["partial"] = True  # data starts mid-cycle in 2005


def cycles_in(a, b):
    return [c for c in CYC if c["a"] <= pd.Timestamp(b) and c["b"] >= pd.Timestamp(a)]


def events_in_year(y):
    return [n for n, e in K.EVENTS.items() if pd.Timestamp(e[0]).year <= y <= pd.Timestamp(e[1] or LAST).year
            and (pd.Timestamp(e[0]).year == y or (e[1] and (pd.Timestamp(e[1]) - pd.Timestamp(e[0])).days < 900))]


# ---------------------------------------------------------------- sectors
SECTOR_YEARS = {}


def sector_notes():
    spy_y = yearly(SPY)
    rows = []
    for name, (fund, desc, members, related) in K.SECTORS.items():
        body = [f"# {name}\n", fix_text(desc) + "\n"]
        meta = {"type": "sector", "fund": fund or "none", "tags": ["stocks", "sector"]}
        if fund and fund in PX:
            st = stats(PX[fund]); yr = yearly(PX[fund]); SECTOR_YEARS[name] = yr
            meta.update(cagr=round(st["cagr"], 4), worst_drop=round(st["dd"], 3))
            beta = R[fund].cov(R["SPY"]) / R["SPY"].var()
            body.append(f"## Measured ({fund} fund, {st['start'].year} to {LAST.date()})\n"
                        f"- {pc(st['cagr'], 1)} a year ([[Yearly return (CAGR)|CAGR]]) vs {pc(stats(SPY.loc[st['start']:])['cagr'], 1)} for the [[S&P 500]]\n"
                        f"- [[Sharpe ratio]] {st['sharpe']:.2f} · [[Volatility]] {pc(st['vol'], 0, False)} · [[Beta]] {beta:.2f}\n"
                        f"- Worst drop {pc(st['dd'])} ({ddate(st['dd_peak'])} to {ddate(st['dd_low'])})"
                        + (f", back to the old high on {ddate(st['dd_back'])}" if st["dd_back"] else ", not yet back to the old high"))
            best = max(yr, key=yr.get); worst = min(yr, key=yr.get)
            body.append(f"- Best year {year_link(best)} {pc(yr[best])}, worst {year_link(worst)} {pc(yr[worst])}\n")
            body.append("| Year | " + name + " | S&P 500 | Gap |\n|---|---|---|---|")
            for y in sorted(yr):
                body.append(f"| {year_link(y, True)} | {pc(yr[y])} | {pc(spy_y.get(y, np.nan))} | {pc(yr[y] - spy_y.get(y, np.nan))} |")
            body.append("")
            rows.append((name, fund, st))
        else:
            rows.append((name, fund, None))
        mem = [t for t in members if t in PX.columns]
        body.append("## Big companies\n" + " · ".join(co(t) if t in CO_NAME else f"{t}" for t in mem) + "\n")
        sec_events = [n for n, e in K.EVENTS.items() if (fund and e[4] == fund) or name in e[3]]
        if sec_events:
            body.append("Events: " + links(sec_events) + "\n")
        body.append(f"Related: {links(rel(related))} · Traded by {agent('Sector rotation')} · All sectors: [[Stock sectors]]")
        note(S / "Sectors", name, meta, "\n".join(body))
    idx = ["# Stock sectors\n", "The S&P 500 is split into 11 sectors (the GICS system). The bot's data has a fund for 10 of them, which is what "
           + agent("Sector rotation") + " trades.\n", "| Sector | Fund | Per year | Sharpe | Worst drop |", "|---|---|---|---|---|"]
    for name, fund, st in sorted(rows, key=lambda x: -(x[2]["cagr"] if x[2] else -9)):
        idx.append(f"| [[{name}]] | {fund or 'not in data'} | {pc(st['cagr'], 1) if st else 'n/a'} | {format(st['sharpe'], '.2f') if st else 'n/a'} | {pc(st['dd']) if st else 'n/a'} |")
    idx.append("\nAlso: [[Defensive sectors]] · [[Cyclical sectors]] · [[Stock findings - Sector leadership]] · [[Stock market web]]")
    note(S / "Sectors", "Stock sectors", {"type": "index", "tags": ["stocks", "sector", "hub"]}, "\n".join(idx))


# ---------------------------------------------------------------- companies
CO_YEARS = {}


def company_notes():
    rows = []
    for t, (name, sector, founded, desc, related) in K.COMPANIES.items():
        if t not in PX.columns:
            continue
        p = PX[t].dropna(); st = stats(p); yr = yearly(p); CO_YEARS[t] = yr
        s0 = st["start"]
        spy_st = stats(SPY.loc[s0:])
        rr = R[t].dropna(); beta = rr.cov(R["SPY"].reindex(rr.index)) / R["SPY"].reindex(rr.index).var()
        corr = rr.corr(R["SPY"].reindex(rr.index))
        a, b = tenure(t)
        ten = ("in the S&P 500 list for the whole period" if a is not None and a <= MEM["date"].iloc[0] and b is None else
               (f"in the S&P 500 list from {a.year}" + (f" to {b.year}" if b else "") if a is not None else "never in the S&P 500 list"))
        grow = 10000 * (1 + st["total"])
        best = max(yr, key=yr.get); worst = min(yr, key=yr.get)
        fund = K.SECTORS[sector][0]
        rows.append((t, name, sector, st, spy_st, beta))
        evs = [n for n, e in K.EVENTS.items() if e[4] == t or t in e[3] or name in e[3] or f"[[{t}" in e[2]]
        body = [f"# {name}\n", f"**Ticker** {t} · **Sector** [[{sector}]] · **Founded** {founded} · {ten}\n", fix_text(desc) + "\n",
                f"## Measured ({s0.year} to {LAST.date()}, dividends reinvested)",
                f"- $10,000 became ${grow:,.0f}: {pc(st['cagr'], 1)} a year vs {pc(spy_st['cagr'], 1)} for the [[S&P 500]] over the same years"
                + (" (beat it)" if st["cagr"] > spy_st["cagr"] else " (trailed it)"),
                f"- [[Sharpe ratio]] {st['sharpe']:.2f} vs {spy_st['sharpe']:.2f} · [[Volatility]] {pc(st['vol'], 0, False)} · [[Beta]] {beta:.2f} · [[Correlation]] with the market {corr:.2f}",
                f"- Worst drop {pc(st['dd'])} ({ddate(st['dd_peak'])} to {ddate(st['dd_low'])})"
                + (f", back to the old high on {ddate(st['dd_back'])}" if st["dd_back"] else ", still below that old high"),
                f"- Best year {year_link(best)} {pc(yr[best])} · worst year {year_link(worst)} {pc(yr[worst])}",
                f"- Up in {sum(v > 0 for v in yr.values())} of {len(yr)} calendar years; beat the S&P 500 in "
                f"{sum(yr[y] > yearly(SPY.loc[s0:]).get(y, 9) for y in yr)}\n"]
        body.append("## By year\n" + " · ".join(f"{year_link(y)} {pc(v)}" for y, v in yr.items()) + "\n")
        if evs:
            body.append("Events: " + links(evs) + "\n")
        body.append(f"Related: {links(rel(related))} · Sector fund: {fund or 'none'} ([[{sector}]]) · All companies: [[Major companies]]")
        note(S / "Companies", name, {"type": "company", "ticker": t, "sector": sector, "cagr": round(st["cagr"], 4),
                                     "worst_drop": round(st["dd"], 3), "beta": round(beta, 2), "tags": ["stocks", "company"]}, "\n".join(body))
    idx = ["# Major companies\n", f"{len(rows)} of the biggest and best-known US companies, measured from the bot's own price data "
           "(dividends reinvested). 'vs S&P' compares with the S&P 500 over the same years. Picking these names today is itself "
           "[[Survivorship bias]]: they are famous because they won.\n",
           "| Company | Sector | Since | Per year | vs S&P | Worst drop | Beta |", "|---|---|---|---|---|---|---|"]
    for t, name, sector, st, spy_st, beta in sorted(rows, key=lambda x: -x[3]["cagr"]):
        idx.append(f"| {co(t, True)} | [[{sector}]] | {st['start'].year} | {pc(st['cagr'], 1)} | {pc(st['cagr'] - spy_st['cagr'], 1)} | {pc(st['dd'])} | {beta:.2f} |")
    idx.append("\nAlso: [[Magnificent Seven]] · [[Stock sectors]] · [[Stock findings - Few stocks drive the market]] · [[Stock market web]]")
    note(S / "Companies", "Major companies", {"type": "index", "tags": ["stocks", "company", "hub"]}, "\n".join(idx))


# ---------------------------------------------------------------- events
EV_ROWS = {}


def event_notes():
    rows = []
    for name, (a, b, story, related, tk) in K.EVENTS.items():
        a = pd.Timestamp(a); b = pd.Timestamp(b) if b else LAST
        spy = window(SPY, a, b)
        seg = SPY.loc[a - pd.Timedelta(days=5):b]
        seg = SPY.loc[seg.index[0]:b] if len(seg) else seg
        wr = SPYR.loc[a:b]
        worst = (wr.idxmin(), wr.min()) if len(wr) else None
        bestd = (wr.idxmax(), wr.max()) if len(wr) else None
        ddw = (seg / seg.cummax() - 1).min() if len(seg) else np.nan
        after3 = window(SPY, b + pd.Timedelta(days=1), b + pd.Timedelta(days=91)) if b < LAST - pd.Timedelta(days=91) else np.nan
        after12 = window(SPY, b + pd.Timedelta(days=1), b + pd.Timedelta(days=365)) if b < LAST - pd.Timedelta(days=365) else np.nan
        btc = window(BTC, a, b) if a > BTC.index[0] else np.nan
        EV_ROWS[name] = (a, b, spy)
        lines = [f"# {name}\n", f"**When** {ddate(a)} to {'today' if b == LAST else ddate(b)} · **Year** {year_link(a.year)}\n", fix_text(story) + "\n", "## Measured"]
        lines.append(f"- [[S&P 500]] over the window: {pc(spy, 1)}" + (f"; deepest fall inside it {pc(ddw, 1)}" if np.isfinite(ddw) and ddw < -0.02 else ""))
        if worst and worst[1] < -0.015:
            lines.append(f"- Worst day: {ddate(worst[0])} ({pc(worst[1], 1)}); best day: {ddate(bestd[0])} ({pc(bestd[1], 1)})")
        if tk and tk in PX:
            lab = CO_NAME.get(tk) or FUND_SECTOR.get(tk) or FUNDS.get(tk)
            lines.append(f"- {tk} ({L(lab) if lab else FUND_DESC.get(tk, tk)}): {pc(window(PX[tk], a, b), 1)}")
        if np.isfinite(btc):
            lines.append(f"- [[Bitcoin]] over the same days: {pc(btc, 1)}")
        if np.isfinite(after3) or np.isfinite(after12):
            lines.append(f"- What the S&P 500 did next: {pc(after3, 1)} in the following 3 months" + (f", {pc(after12, 1)} in the following 12" if np.isfinite(after12) else ""))
        cyc = cycles_in(a, b)
        lines.append("")
        ctx = [L(c["name"]) for c in cyc]
        cm = crypto_month(a)
        lines.append("Market at the time: " + " · ".join(ctx + ([L(cm)] if cm else [])))
        lines.append(f"\nRelated: {links(rel(related))} · All events: [[US market events]]")
        note(S / "Events", name, {"type": "stock-event", "start": str(a.date()), "end": str(b.date()), "spy": round(spy, 4) if np.isfinite(spy) else "n/a",
                                  "tags": ["stocks", "event"]}, "\n".join(lines))
        rows.append((a, name, spy, ddw))
    idx = ["# US market events\n", "The big moments in US stocks since 2006, each measured from the bot's data. Crypto's own list: [[Market events]].\n",
           "| When | Event | S&P 500 over it | Deepest fall inside |", "|---|---|---|---|"]
    for a, name, spy, ddw in sorted(rows):
        idx.append(f"| {a.date()} | [[{name}]] | {pc(spy, 1)} | {pc(ddw, 1)} |")
    idx.append("\nAlso: [[Stock market cycles]] · [[Rate hikes and cuts]] · [[Recession]] · [[Stock findings - Biggest days]] · [[Stock market web]]")
    note(S / "Events", "US market events", {"type": "index", "tags": ["stocks", "event", "hub"]}, "\n".join(idx))


# ---------------------------------------------------------------- cycles
def cycle_notes():
    secs = {n: v[0] for n, v in K.SECTORS.items() if v[0] in PX}
    idx = ["# Stock market cycles\n", "Every [[Bull market|bull]] and [[Bear market|bear]] market in the S&P 500 since 2005 by the usual rule: "
           "a bear market is a fall of 20% or more from a high (on closing prices with dividends), a bull market is the climb that follows. "
           "Crypto's own: [[Market cycles]].\n", "| Cycle | From | To | Days | Move |", "|---|---|---|---|---|"]
    for i, c in enumerate(CYC):
        a, b = c["a"], c["b"]
        days = (b - a).days
        sec = sorted(((n, window(PX[f], a + pd.Timedelta(days=1), b)) for n, f in secs.items()), key=lambda x: -x[1])
        cos = sorted(((t, window(PX[t], a + pd.Timedelta(days=1), b)) for t in K.COMPANIES if t in PX and PX[t].loc[:a].notna().any()), key=lambda x: -x[1] if np.isfinite(x[1]) else 9)
        evs = [n for n, (ea, eb, _) in EV_ROWS.items() if a <= ea <= b]
        btc = window(BTC, a, b) if a > BTC.index[0] else np.nan
        prev_c = CYC[i - 1]["name"] if i else None
        next_c = CYC[i + 1]["name"] if i + 1 < len(CYC) else None
        lines = [f"# {c['name']}\n",
                 f"**From** {ddate(a)} **to** {ddate(b)}{' (still going)' if c['ongoing'] else ''} · {days} days · S&P 500 {pc(c['move'], 0)}"
                 + (" (the data starts partway through this one)" if c.get("partial") else "") + "\n",
                 f"- Sector funds over it, best to worst: " + ", ".join(f"[[{n}]] {pc(v)}" for n, v in sec),
                 f"- Best of the [[Major companies]]: " + ", ".join(f"{co(t)} {pc(v)}" for t, v in cos[:5]),
                 f"- Worst: " + ", ".join(f"{co(t)} {pc(v)}" for t, v in cos[-5:][::-1])]
        if np.isfinite(btc):
            lines.append(f"- [[Bitcoin]] over the same days: {pc(btc)}")
        lines.append("- Years: " + " · ".join(year_link(y) for y in range(a.year, b.year + 1)))
        if evs:
            lines.append("- Events: " + links(evs))
        lines.append("\n" + " · ".join(x for x in [f"← [[{prev_c}]]" if prev_c else "", f"[[{next_c}]] →" if next_c else "", "[[Stock market cycles]]",
                                                     f"[[{'Bull market' if c['kind'] == 'bull' else 'Bear market'}]]"] if x))
        note(S / "Cycles", c["name"], {"type": "stock-cycle", "kind": c["kind"], "start": str(a.date()), "end": str(b.date()),
                                       "move": round(c["move"], 4), "tags": ["stocks", "cycle"]}, "\n".join(lines))
        idx.append(f"| [[{c['name']}]] | {a.date()} | {'now' if c['ongoing'] else b.date()} | {days} | {pc(c['move'])} |")
    idx.append("\nFindings: [[Stock findings - Drops and recoveries]] · [[Stock findings - Above and below the 200-day average]] · [[Stock market web]]")
    note(S / "Cycles", "Stock market cycles", {"type": "index", "tags": ["stocks", "cycle", "hub"]}, "\n".join(idx))


# ---------------------------------------------------------------- macro, people, concepts
def fund_block(t):
    st = stats(PX[t])
    yr = yearly(PX[t])
    best = max(yr, key=yr.get); worst = min(yr, key=yr.get)
    corr = R[t].corr(R["SPY"])
    return (f"## Measured: {t} ({FUND_DESC[t]}), {st['start'].year} to {LAST.date()}\n"
            f"- {pc(st['cagr'], 1)} a year · [[Sharpe ratio]] {st['sharpe']:.2f} · [[Volatility]] {pc(st['vol'], 0, False)} · daily [[Correlation]] with the S&P 500 {corr:.2f}\n"
            f"- Worst drop {pc(st['dd'])} ({ddate(st['dd_peak'])} to {ddate(st['dd_low'])})" + (f", recovered {ddate(st['dd_back'])}" if st["dd_back"] else ", not recovered yet") + "\n"
            f"- Best year {year_link(best)} {pc(yr[best])}, worst {year_link(worst)} {pc(yr[worst])}\n")


def macro_notes():
    fund_for = {}
    for t, n in FUNDS.items():
        fund_for.setdefault(n, []).append(t)
    for name, (text, related) in K.MACRO.items():
        body = [f"# {name}\n", fix_text(text) + "\n"]
        for t in fund_for.get(name, []):
            if t in PX:
                body.append(fund_block(t))
        if name == "Rate hikes and cuts":
            body.append("| Fed | From | To | What happened | S&P 500 | Long bonds (TLT) |\n|---|---|---|---|---|---|")
            for lab, a, b, what in K.RATE_CYCLES:
                body.append(f"| {lab} | {a} | {b} | {what} | {pc(window(SPY, a, b))} | {pc(window(PX['TLT'], a, b))} |")
            body.append("")
        if name == "Recession":
            body.append("| Recession | From | To | S&P 500 during it | Worst point vs the prior high |\n|---|---|---|---|---|")
            for lab, a, b in K.RECESSIONS:
                pre = SPY.loc[:a].max()
                low = SPY.loc[a:b].min()
                body.append(f"| {lab} | {a[:7]} | {b[:7]} | {pc(window(SPY, a, b))} | {pc(low / pre - 1)} |")
            body.append("\nIn both, the stock market's low came before the recession ended.\n")
        if name == "Magnificent Seven":
            m7 = ["AAPL", "MSFT", "NVDA", "AMZN", "GOOGL", "META", "TSLA"]
            body.append("| Company | 2023 | 2024 | 2025 |\n|---|---|---|---|")
            for t in m7:
                body.append(f"| {co(t, True)} | " + " | ".join(pc(CO_YEARS.get(t, {}).get(y, np.nan)) for y in (2023, 2024, 2025)) + " |")
            body.append(f"| S&P 500 | " + " | ".join(pc(yearly(SPY).get(y, np.nan)) for y in (2023, 2024, 2025)) + " |\n")
        evs = [n for n, e in K.EVENTS.items() if name in e[3]]
        if evs:
            body.append("Events: " + links(evs) + "\n")
        body.append(f"Related: {links(rel(related))} · [[Markets and the economy]]")
        note(S / "Macro", name, {"type": "macro", "tags": ["stocks", "macro"]}, "\n".join(body))
    idx = ["# Markets and the economy\n", "The forces behind stock prices: the Fed, rates, inflation, recessions, and the other asset classes the stock agents can hold.\n"]
    idx.append("## Economy\n" + links(["Federal Reserve", "Interest rates", "Fed funds rate", "Rate hikes and cuts", "Inflation", "Recession", "Yield curve", "Quantitative easing", "Global financial crisis (2007-2009)"]) + "\n")
    idx.append("## The stock market\n" + links(["S&P 500", "Nasdaq-100", "Small caps", "Magnificent Seven", "Market breadth", "Index funds", "ETF", "Index reconstitution", "VIX", "Earnings", "Price-to-earnings ratio", "Dividends", "Total return", "Stock buybacks", "Defensive sectors", "Cyclical sectors"]) + "\n")
    idx.append("## Other assets\n" + links(["Treasury bonds", "T-bills", "Gold", "Commodities", "Real estate investment trusts", "International stocks", "Emerging markets"]) + "\n")
    idx.append("[[Stock market web]]")
    note(S / "Macro", "Markets and the economy", {"type": "index", "tags": ["stocks", "macro", "hub"]}, "\n".join(idx))


def people_notes():
    for name, (role, text, related) in K.PEOPLE.items():
        evs = [n for n, e in K.EVENTS.items() if name in e[3] or f"[[{name}]]" in e[2]]
        body = f"# {name}\n\n**{role}**\n\n{fix_text(text)}\n\n" + (f"Events: {links(evs)}\n\n" if evs else "") + f"Related: {links(rel(related))} · [[Who's who in stocks]]"
        note(S / "Who", name, {"type": "who", "tags": ["stocks", "who"]}, body)
    note(S / "Who", "Who's who in stocks", {"type": "index", "tags": ["stocks", "who", "hub"]},
         "# Who's who in stocks\n\n" + "\n".join(f"- [[{n}]]: {v[0]}" for n, v in K.PEOPLE.items()) + "\n\nCrypto's: [[Who's who]] · [[Stock market web]]")


def concept_notes():
    for name, (text, related) in K.CONCEPTS.items():
        users = [a for a, ls in K.AGENT_LINKS.items() if name in ls]
        body = f"# {name}\n\n{fix_text(text)}\n\n" + (f"Stock agents it explains: {', '.join(agent(a) for a in users)}\n\n" if users else "") + \
            f"Related: {links(rel(related))} · [[Strategy concepts]] · [[Concepts]]"
        note(V / "Concepts", name, {"type": "concept", "tags": ["concept", "stocks"]}, body)
    note(V / "Concepts", "Strategy concepts", {"type": "index", "tags": ["concept", "hub"]},
         "# Strategy concepts\n\nIdeas behind the stock agents and how to judge them, added with the stock side of the brain.\n\n"
         + "\n".join(f"- [[{n}]]" for n in K.CONCEPTS) + "\n\nAll: [[Concepts]] · [[Stock market web]]")


# ---------------------------------------------------------------- findings from the stock data
def F(name, meta, body):
    note(S / "Findings", name, {"type": "stock-finding", **meta, "tags": ["stocks", "finding"]}, body + "\n\nAll: [[Stock findings]]")


def findings():
    out = []
    spy_st = stats(SPY)
    yrs = (SPY.index[-1] - SPY.index[0]).days / 365.25

    # 1. missing the best days
    rs = SPYR.sort_values()
    def cagr_wo(best_n=0, worst_n=0):
        r = SPYR.copy()
        if best_n: r = r.drop(rs.index[-best_n:])
        if worst_n: r = r.drop(rs.index[:worst_n])
        return (1 + r).prod() ** (1 / yrs) - 1
    top10 = rs.index[-10:]; bot10 = rs.index[:10]
    near = sum(any(abs((d - w).days) <= 30 for w in bot10) for d in top10)
    above = (SPY > SPY.rolling(200).mean()).shift(1)
    best_below = sum(not bool(above.get(d, True)) for d in rs.index[-20:])
    n = "Stock findings - Missing the best days"
    F(n, {"cagr_all": round(spy_st["cagr"], 4)},
      f"# {n}\n\nWhat happens to {SPY.index[0].year}-{LAST.year} S&P 500 returns (SPY with dividends) if you were out of the market on a few of its best days?\n\n"
      "| Case | Per year |\n|---|---|\n" + f"| Stayed in every day | {pc(spy_st['cagr'], 1)} |\n" +
      "".join(f"| Missed the best {k} days | {pc(cagr_wo(best_n=k), 1)} |\n" for k in (5, 10, 20, 40)) +
      "".join(f"| Missed the worst {k} days | {pc(cagr_wo(worst_n=k), 1)} |\n" for k in (10, 20)) +
      f"| Missed both the best and worst 20 | {pc(cagr_wo(20, 20), 1)} |\n\n"
      f"- {near} of the 10 best days came within a month of one of the 10 worst days: the biggest up days happen in panics, not calm markets.\n"
      f"- {best_below} of the 20 best days came when the S&P 500 was below its [[200-day moving average]], when a trend rule like {agent('S&P 500 trend switch')} is usually out.\n"
      "- So 'missing the best days' and 'missing the worst days' mostly go together, which is why trend rules cut drops without always cutting returns much.\n\n"
      f"Related: [[Time in market]] · [[Stock findings - Biggest days]] · {agent('S&P 500 buy and hold')}")
    out.append(n)

    # 2. biggest days
    n = "Stock findings - Biggest days"
    def ev_for(d):
        hits = [nm for nm, (a, b, _) in EV_ROWS.items() if a - pd.Timedelta(days=3) <= d <= (b if (b - a).days < 400 else a + pd.Timedelta(days=60))]
        return ", ".join(L(h, None, True) for h in hits[:2]) or ""
    body = f"# {n}\n\nThe S&P 500's (SPY's) 10 best and 10 worst days since {SPY.index[0].year}, with the event around them.\n\n## Worst\n| Day | Move | Around |\n|---|---|---|\n"
    body += "".join(f"| {d.date()} | {pc(v, 1)} | {ev_for(d)} |\n" for d, v in rs.iloc[:10].items())
    body += "\n## Best\n| Day | Move | Around |\n|---|---|---|\n" + "".join(f"| {d.date()} | {pc(v, 1)} | {ev_for(d)} |\n" for d, v in rs.iloc[::-1][:10].items())
    yc = pd.Series({y: (SPYR[SPYR.index.year == y].abs() > 0.02).sum() for y in YEARS})
    body += f"\nDays with a move bigger than 2% by year (calm vs wild years): " + " · ".join(f"{year_link(y)} {int(v)}" for y, v in yc.items())
    body += "\n\nRelated: [[VIX]] · [[Volatility]] · [[Tail risk]] · [[US market events]]"
    F(n, {}, body); out.append(n)

    # 3. seasonality
    mr = SPY.resample("ME").last().pct_change().dropna()
    bymo = mr.groupby(mr.index.month).agg(["mean", lambda x: (x > 0).mean()])
    winter = [v for (y, m), v in mr.groupby([mr.index.year, mr.index.month]).first().items() if m in (11, 12, 1, 2, 3, 4)]
    summer = [v for (y, m), v in mr.groupby([mr.index.year, mr.index.month]).first().items() if m in (5, 6, 7, 8, 9, 10)]
    idx = SPYR.index; per = idx.to_period("M")
    pos_from_end = pd.Series(range(len(idx)), index=idx).groupby(per).transform(lambda s: s.max() - s)
    pos_from_start = pd.Series(range(len(idx)), index=idx).groupby(per).transform(lambda s: s - s.min())
    tom = (pos_from_end == 0) | (pos_from_start <= 2)
    n = "Stock findings - Seasonality"
    F(n, {}, f"# {n}\n\nDo calendar patterns show up in the S&P 500 since {SPY.index[0].year}?\n\n| Month | Average | Up how often |\n|---|---|---|\n"
      + "".join(f"| {MONTHS[m - 1]} | {pc(r['mean'], 1)} | {pc(r.iloc[1], 0, False)} |\n" for m, r in bymo.iterrows())
      + f"\n- 'Sell in May': November-April months averaged {pc(np.mean(winter), 2)}, May-October {pc(np.mean(summer), 2)} a month.\n"
      f"- Turn of the month (last day + first 3 days): {pc(SPYR[tom].mean(), 3)} a day on average vs {pc(SPYR[~tom].mean(), 3)} on other days.\n"
      "- With about 20 of each month in the sample, one bad year moves a month's average a lot. The crypto tests found calendar rules were noise "
      "([[Lesson - Calendar effects are noise]]), and these gaps are small next to the market's normal swings.\n\n"
      "Related: [[Findings - Turn of the month]] · [[Turn of the month]] · [[Base rate]] · [[Few independent cases|Lesson - Few independent cases]]".replace("[[Few independent cases|Lesson - Few independent cases]]", "[[Lesson - Few independent cases]]"))
    out.append(n)

    # 4. above / below 200-day
    ab = above.reindex(SPYR.index).fillna(True).astype(bool)
    up, dn = SPYR[ab], SPYR[~ab]
    switch = (1 + SPYR.where(ab, (1 + PX["BIL"].pct_change()).reindex(SPYR.index).fillna(1) - 1)).cumprod()
    sw = stats(switch)
    flips = int((ab != ab.shift()).sum())
    n = "Stock findings - Above and below the 200-day average"
    F(n, {}, f"# {n}\n\nThe S&P 500 split by whether it closed above its [[200-day moving average]] the day before.\n\n| | Share of days | Average day | Yearly volatility | Up days |\n|---|---|---|---|---|\n"
      f"| Above | {pc(len(up) / len(SPYR), 0, False)} | {pc(up.mean(), 3)} | {pc(up.std() * np.sqrt(252), 0, False)} | {pc((up > 0).mean(), 0, False)} |\n"
      f"| Below | {pc(len(dn) / len(SPYR), 0, False)} | {pc(dn.mean(), 3)} | {pc(dn.std() * np.sqrt(252), 0, False)} | {pc((dn > 0).mean(), 0, False)} |\n\n"
      f"- Below the line the market was about {dn.std() / up.std():.1f} times as wild. That is the real edge of a trend rule: it steps aside when markets are dangerous.\n"
      + (f"- But the average day below the line was not worse ({pc(dn.mean(), 3)} vs {pc(up.mean(), 3)}), because the biggest rebound days happen there too ([[Stock findings - Missing the best days]]). So a trend switch mainly buys a smaller worst drop, and can cost some return.\n" if dn.mean() >= up.mean() else
         f"- The average day below the line was also worse ({pc(dn.mean(), 3)} vs {pc(up.mean(), 3)}).\n")
      + f"- A daily switch (S&P 500 above the line, T-bills below, no costs) made {pc(sw['cagr'], 1)} a year with a worst drop of {pc(sw['dd'])} vs {pc(spy_st['cagr'], 1)} and {pc(spy_st['dd'])} for holding. "
      f"It flipped {flips} times, so costs and [[Whipsaw|whipsaws]] matter; the real agents decide weekly or monthly.\n\n"
      f"Agents: {agent('S&P 500 trend switch')} · {agent('Nasdaq trend switch')} · {agent('Stock Twin Trend')} · Crypto: [[Lesson - Trend following works in crypto]] · Related: [[Trend following]] · [[Absolute momentum]]")
    out.append(n)

    # 5. after big down days
    rows = []
    for thr in (-0.02, -0.03, -0.04):
        ds = SPYR[SPYR <= thr].index
        fw = {}
        for h in (1, 5, 21, 63):
            fwd = SPY.shift(-h) / SPY - 1
            v = fwd.reindex(ds).dropna()
            fw[h] = (v.mean(), (v > 0).mean())
        rows.append((thr, len(ds), fw))
    base = {h: (SPY.shift(-h) / SPY - 1).dropna() for h in (1, 5, 21, 63)}
    n = "Stock findings - After big down days"
    F(n, {}, f"# {n}\n\nWhat the S&P 500 did after a big one-day drop, against any day.\n\n| After a drop of | Times | Next day | Next week | Next month | Next 3 months |\n|---|---|---|---|---|---|\n"
      + "".join(f"| {pc(t, 0)} or worse | {c} | " + " | ".join(f"{pc(fw[h][0], 1)} ({pc(fw[h][1], 0, False)} up)" for h in (1, 5, 21, 63)) + " |\n" for t, c, fw in rows)
      + "| Any day | " + str(len(SPYR)) + " | " + " | ".join(f"{pc(base[h].mean(), 1)} ({pc((base[h] > 0).mean(), 0, False)} up)" for h in (1, 5, 21, 63)) + " |\n\n"
      "- Bounces after big drops were bigger on average than normal, but so were the swings: big drops cluster, and many came in 2008 and 2020 when the next drop was often worse.\n"
      "- This is the idea behind " + agent("Dip buyer") + ", which still had the worst drop of all stock agents. Crypto found the same: [[Lesson - Buying dips failed]].\n\n"
      "Related: [[Mean reversion]] · [[Capitulation]] · [[Stock findings - Biggest days]]")
    out.append(n)

    # 6. drops and recoveries
    dd = SPY / SPY.cummax() - 1
    eps, inn = [], False
    for t, v in dd.items():
        if not inn and v < 0:
            inn, low_t, low_v, pk = True, t, v, prev_t
        elif inn:
            if v < low_v:
                low_t, low_v = t, v
            if v == 0:
                if low_v <= -0.10:
                    eps.append((pk, low_t, t, low_v))
                inn = False
        prev_t = t
    if inn and low_v <= -0.10:
        eps.append((pk, low_t, None, low_v))
    cm = SPY.cummax()
    inside = [(pa, pb, SPY[pb] / SPY[pa] - 1) for kind, pa, pb in find_cycles(SPY, 0.10) if kind == "bear" and SPY[pa] < cm[pa] * 0.999]
    mo = lambda x, y: ("<1" if (y - x).days < 30 else f"{(y - x).days / 30.4:.0f}")
    n = "Stock findings - Drops and recoveries"
    F(n, {}, f"# {n}\n\nEvery fall of 10% or more in the S&P 500 (with dividends) since {SPY.index[0].year}, and how long it took to get back to the high it fell from. Each row runs from a record high to the next time the market got back to it.\n\n| Peak | Bottom | Drop | Months down | Months to recover | Back at the high |\n|---|---|---|---|---|---|\n"
      + "".join(f"| {a.date()} | {lo.date()} | {pc(v)} | {mo(a, lo)} | {mo(lo, b) if b else ''} | {b.date() if b else 'not yet'} |\n" for a, lo, b, v in eps)
      + ("\nFalls of 10% or more that happened inside a longer slump, before the old record was regained: "
         + ", ".join(f"{ddate(a)} to {ddate(b)} ({pc(v)})" for a, b, v in inside) + ".\n" if inside else "")
      + f"\n- {len(eps)} falls of 10%+ from a record in about {yrs:.0f} years: roughly one every {yrs / max(len(eps), 1):.1f} years.\n"
      "- Deeper drops usually took longer to repair. The 2020 crash was the exception: the Fed and Congress acted fast and it was repaired within months.\n\n"
      "Related: [[Recovery time]] · [[Drawdown]] · [[Stock market cycles]] · [[Sequence risk]]")
    out.append(n)

    # 7. few stocks drive the market
    stocks = [c for c in PX.columns if c not in E.__dict__.get("NOT_STOCKS", set()) and c not in FUNDS and c not in FUND_SECTOR]
    full = [c for c in stocks if PX[c].loc[:"2005-01-31"].notna().any()]
    tot = {c: PX[c].dropna().iloc[-1] / PX[c].dropna().iloc[0] - 1 for c in full}
    spy_tot = SPY.iloc[-1] / SPY.iloc[0] - 1
    live = [c for c in full if PX[c].dropna().index[-1] >= LAST - pd.Timedelta(days=10)]
    beat = sum(tot[c] > spy_tot for c in full)
    neg = sum(tot[c] < 0 for c in full)
    med = np.median([tot[c] for c in full])
    gains = pd.Series(tot)
    top = gains.sort_values(ascending=False)
    share = top.iloc[:max(1, len(top) // 10)].clip(lower=0).sum() / top.clip(lower=0).sum()
    n = "Stock findings - Few stocks drive the market"
    F(n, {"stocks": len(full)},
      f"# {n}\n\nOf the {len(full)} stocks in the bot's data that were already trading in January 2005 (S&P 500 members at some point since 2005):\n\n"
      f"- {beat} ({pc(beat / len(full), 0, False)}) beat the S&P 500's {pc(spy_tot, 0)} total return to {LAST.date()}; {neg} lost money.\n"
      f"- The median stock returned {pc(med, 0)}, less than the index: a few huge winners pull the average up.\n"
      f"- The top tenth of stocks produced {pc(share, 0, False)} of all the gains.\n"
      + (f"- All {len(full)} of them still trade today: the free data has no prices for companies that were bought out or went bust, so this list is only the survivors "
         "and the real share of stocks that beat the index was lower ([[Survivorship bias]]).\n\n" if len(live) == len(full) else
         f"- {len(full) - len(live)} of them no longer trade, and companies whose data vanished entirely are missing, so the real share that beat the index was lower ([[Survivorship bias]]).\n\n")
      +
      "| Biggest winners | Total return |\n|---|---|\n" + "".join(f"| {co(t, True) if t in CO_NAME else t} | {pc(v, 0)} |\n" for t, v in top.iloc[:12].items()) +
      "\nThis is why picking a handful of stocks usually trails the index, and why every stock agent is compared with "
      + agent("S&P 500 buy and hold") + ". See [[Lesson - Stock switching lost to holding the S&P 500]].\n\nRelated: [[Index funds]] · [[Market breadth]] · [[Equal weight vs cap weight]] · [[Major companies]]")
    out.append(n)

    # 8 & 9. factor sorts among current members (calm vs wild, momentum), yearly / monthly rebalance
    me = PX.resample("ME").last()
    mret = me.pct_change(fill_method=None)
    vol = R.rolling(252, min_periods=200).std().resample("ME").last()
    mom = me.shift(1) / me.shift(12) - 1
    memb = E.load_members(me.index)

    def quint(score, label, hi_good):
        rows = {q: [] for q in range(5)}
        for i in range(12, len(me) - 1):
            d = me.index[i]
            names = [c for c in memb.iloc[i] if c in score.columns]
            s = score.loc[d, names].dropna()
            nxt = mret.iloc[i + 1].reindex(s.index)
            ok = nxt.notna()
            s, nxt = s[ok], nxt[ok]
            if len(s) < 100:
                continue
            q = pd.qcut(s.rank(method="first"), 5, labels=False)
            for k in range(5):
                rows[k].append(nxt[q == k].mean())
        res = []
        for k in range(5):
            r = pd.Series(rows[k]).clip(-0.9, 3)
            c = (1 + r).prod() ** (12 / len(r)) - 1
            res.append((k, c, r.std() * np.sqrt(12), r.mean() / r.std() * np.sqrt(12), ((1 + r).cumprod() / (1 + r).cumprod().cummax() - 1).min()))
        return res

    qv = quint(vol, "volatility", False)
    n = "Stock findings - Calm vs wild stocks"
    F(n, {}, f"# {n}\n\nEach month, S&P 500 members (as listed at the time) were split into five equal groups by their past year's [[Volatility]], "
      "held equally weighted for a month, no costs.\n\n| Group | Per year | Volatility | Sharpe | Worst drop |\n|---|---|---|---|---|\n"
      + "".join(f"| {['Calmest', 'Calm', 'Middle', 'Wild', 'Wildest'][k]} fifth | {pc(c, 1)} | {pc(v, 0, False)} | {s:.2f} | {pc(d)} |\n" for k, c, v, s, d in qv)
      + f"\n- The calmest fifth made {pc(qv[0][1], 1)} a year against {pc(qv[4][1], 1)} for the wildest, with a worst drop of {pc(qv[0][4])} against {pc(qv[4][4])}: "
      f"Sharpe {qv[0][3]:.2f} vs {qv[4][3]:.2f}. Return per unit of risk fell steadily from calm to wild: the [[Low-volatility anomaly]].\n"
      "- Wild stocks did not pay enough extra to make up for their bigger swings and deeper falls.\n\n"
      f"Agents: {agent('Calm Compounder')} · {agent('Momentum + calm blend')} · Related: [[Factor investing]] · [[Defensive sectors]] · [[Survivorship bias]]")
    out.append(n)

    qm = quint(mom, "momentum", True)
    n = "Stock findings - Momentum stocks"
    F(n, {}, f"# {n}\n\nEach month, S&P 500 members were split into five groups by their return over the past 12 months (skipping the latest month), "
      "held equally weighted for a month, no costs.\n\n| Group | Per year | Volatility | Sharpe | Worst drop |\n|---|---|---|---|---|\n"
      + "".join(f"| {['Biggest losers', 'Losers', 'Middle', 'Winners', 'Biggest winners'][k]} | {pc(c, 1)} | {pc(v, 0, False)} | {s:.2f} | {pc(d)} |\n" for k, c, v, s, d in qm)
      + f"\n- The biggest winners made {pc(qm[4][1], 1)} a year against {pc(qm[0][1], 1)} for the biggest losers and {pc(qm[2][1], 1)} for the middle group"
      + (": in large US stocks since 2005, buying last year's winners did not pay." if qm[4][1] <= max(qm[1][1], qm[2][1]) else ".")
      + " Momentum has a long record in older data; it can vanish for years and suffers sudden reversals ([[Momentum crash]]).\n- That fits what the stock agents found: " + agent("Momentum leaders") + " had one of the lowest Sharpe ratios.\n\n"
      f"Agents: {agent('Momentum leaders')} · {agent('Steady momentum')} · Related: [[Momentum]] · [[Relative strength]] · [[Factor investing]] · Crypto: [[Findings - Time-series momentum]]")
    out.append(n)

    # 10. sector leadership
    sy = pd.DataFrame(SECTOR_YEARS)
    sy = sy[sy.index >= 2006]
    best = sy.idxmax(axis=1); worst = sy.idxmin(axis=1)
    repeat = sum(best.iloc[i - 1] == best.iloc[i] for i in range(1, len(sy)))
    nexts = [sy.iloc[i][best.iloc[i - 1]] - sy.iloc[i].median() for i in range(1, len(sy))]
    top3 = [sum(best.iloc[i - 1] in sy.iloc[i].nlargest(3).index for i in range(1, len(sy)))]
    n = "Stock findings - Sector leadership"
    F(n, {}, f"# {n}\n\nThe best and worst of the 10 sector funds each year (the [[Communication services]] fund isn't in the data).\n\n| Year | Best | Worst | Gap |\n|---|---|---|---|\n"
      + "".join(f"| {year_link(y, True)} | [[{best[y]}]] {pc(sy.loc[y, best[y]])} | [[{worst[y]}]] {pc(sy.loc[y, worst[y]])} | {pc(sy.loc[y, best[y]] - sy.loc[y, worst[y]], 0, False)} |\n" for y in sy.index)
      + f"\n- Last year's best sector was the best again {repeat} times in {len(sy) - 1} years, and in the next year's top three only {top3[0]} times "
      f"(chance alone would give about {0.3 * (len(sy) - 1):.0f}).\n"
      f"- On average last year's winner did {pc(np.mean(nexts), 1)} against the median sector the next year: calendar-year leadership mostly did not carry over. "
      + agent("Sector rotation") + " looks at the last 3 to 12 months instead.\n"
      f"- The median gap between the best and worst sector in a year was {pc(float((sy.max(axis=1) - sy.min(axis=1)).median()), 0, False)}, so sector bets matter a lot, in both directions.\n\n"
      "Related: [[Stock sectors]] · [[Relative strength]] · [[Cyclical sectors]] · [[Defensive sectors]]")
    out.append(n)

    # 11. stocks and bonds
    yc_corr = {y: R["SPY"][R.index.year == y].corr(R["TLT"][R.index.year == y]) for y in YEARS}
    tlt_y = yearly(PX["TLT"]); spy_y = yearly(SPY)
    mix = (0.6 * R["SPY"] + 0.4 * R["AGG"].fillna(0)).dropna()
    mix_m = (1 + mix).cumprod()
    ms = stats(mix_m)
    both_down = [y for y in YEARS if spy_y.get(y, 0) < 0 and tlt_y.get(y, 0) < 0]
    n = "Stock findings - Stocks and bonds together"
    F(n, {}, f"# {n}\n\nDo [[Treasury bonds]] still protect a stock portfolio?\n\n| Year | S&P 500 | Long bonds (TLT) | Daily correlation |\n|---|---|---|---|\n"
      + "".join(f"| {year_link(y, True)} | {pc(spy_y.get(y, np.nan))} | {pc(tlt_y.get(y, np.nan))} | {yc_corr[y]:+.2f} |\n" for y in YEARS)
      + f"\n- 2007-2021: average yearly correlation {np.mean([yc_corr[y] for y in range(2007, 2022)]):+.2f}, negative in {sum(yc_corr[y] < 0 for y in range(2007, 2022))} of 15 years. "
      "Stocks and long bonds moved in opposite directions, so bonds cushioned crashes like 2008 and 2020.\n"
      f"- Since 2022: average {np.mean([yc_corr[y] for y in YEARS if y >= 2022]):+.2f}, positive in {sum(yc_corr[y] > 0 for y in YEARS if y >= 2022)} of {len([y for y in YEARS if y >= 2022])} years. "
      f"When [[Inflation]] drives rates, both can fall together. Years both fell: {', '.join(year_link(y) for y in both_down) or 'none'}.\n"
      f"- A daily-rebalanced [[60-40 portfolio]] (S&P 500 + AGG) made {pc(ms['cagr'], 1)} a year with a worst drop of {pc(ms['dd'])} vs {pc(stats(SPY.loc[ms['start']:])['cagr'], 1)} and {pc(stats(SPY.loc[ms['start']:])['dd'])} for stocks alone.\n\n"
      f"Agents: {agent('All-weather mix')} · {agent('Dual momentum')} · Related: [[Bond crash (2022)]] · [[Diversification]] · [[Risk parity]] · [[Correlation]]")
    out.append(n)

    # 12. stocks and crypto
    b = BTC.pct_change().dropna()
    j = pd.concat([SPYR.rename("spy"), b.rename("btc")], axis=1, sort=True).dropna()
    corr_y = {y: j[j.index.year == y].corr().iloc[0, 1] for y in range(2011, LAST.year + 1) if (j.index.year == y).sum() > 100}
    worst_spy = j["spy"].nsmallest(20)
    n = "Stock findings - Stocks and crypto"
    F(n, {}, f"# {n}\n\nHow [[Bitcoin]] moved with the S&P 500 (days both markets traded).\n\n| Year | Daily correlation | S&P 500 | Bitcoin |\n|---|---|---|---|\n"
      + "".join(f"| {year_link(y, True)} | {c:+.2f} | {pc(spy_y.get(y, np.nan))} | {pc(yearly(BTC).get(y, np.nan))} |\n" for y, c in corr_y.items())
      + f"\n- 2011-2019: average daily correlation {np.mean([c for y, c in corr_y.items() if y < 2020]):+.2f}, so Bitcoin moved on its own. "
      f"2020 onward: {np.mean([c for y, c in corr_y.items() if y >= 2020]):+.2f}. Since the [[Covid stock crash (2020)]] it has traded more like a high-[[Beta]] tech stock.\n"
      f"- On the S&P 500's 20 worst days in this overlap, Bitcoin averaged {pc(j.loc[worst_spy.index, 'btc'].mean(), 1)} and fell on {int((j.loc[worst_spy.index, 'btc'] < 0).sum())} of them: no safe haven in a panic ([[Lesson - Everything is correlated in a crash]]).\n\n"
      "Related: [[Correlation]] · [[Diversification]] · [[Gold]] · Crypto years: [[Years]] · [[Spot Bitcoin ETFs approved (2024)]]")
    out.append(n)

    idx = "# Stock findings\n\nWhat 20 years of S&P 500 prices in the bot's data say. Measured, not hand-written; rebuilt after each new close.\n\n" + \
          "\n".join(f"- [[{x}]]" for x in out) + "\n\nCrypto's: [[Findings]] · [[Trade patterns]] · [[Stock market web]]"
    note(S / "Findings", "Stock findings", {"type": "index", "tags": ["stocks", "finding", "hub"]}, idx)


# ---------------------------------------------------------------- cross-agent patterns in the crypto trade database
def trade_patterns():
    files = sorted((ROOT / "data" / "tradedb").glob("*.parquet"))
    if not files:
        return
    cols = ["agent", "coin", "ret", "days", "dist50", "vol30", "dd_ath", "mom90", "regime"]
    db = pd.concat([pd.read_parquet(f, columns=cols) for f in files], ignore_index=True)
    db = db[np.isfinite(db["ret"])]
    tot = len(db)

    def groups(col, bins, labs):
        d = db.dropna(subset=[col]).assign(b=lambda x: pd.cut(x[col], bins=bins, labels=labs))
        g = d.groupby("b", observed=True)["ret"]
        won = g.apply(lambda x: (x > 0).mean())
        reg = d.groupby(["b", "regime"], observed=True)["ret"].apply(lambda x: (x > 0).mean()).unstack()
        return g.size(), won, g.median(), reg

    v = V / "Findings"
    out = []
    specs = [
        ("Findings - Trade length", "days", [0, 2, 5, 10, 20, 50, 100, 10000], ["1-2 days", "3-5 days", "6-10 days", "11-20 days", "21-50 days", "51-100 days", "over 100 days"],
         "Held for", "how long they were held",
         "This is partly built in: trend rules keep winners and cut losers fast, so long trades are winners by design. The useful point is that a trend agent's profit "
         "comes from a few long rides, so anything that cuts them short (tight stops, early profit-taking) is costly, and fast trading mostly pays fees ([[Lesson - Fees eat fast trading]]).",
         ["Trend following", "Whipsaw", "Time in market"]),
        ("Findings - Entry stretch", "dist50", [-10, -0.2, -0.1, -0.03, 0.03, 0.1, 0.2, 0.4, 100], ["over 20% below", "10-20% below", "3-10% below", "within 3%", "3-10% above", "10-20% above", "20-40% above", "over 40% above"],
         "Price vs its 50-day average", "how far the price was from its 50-day average at entry",
         "Trades started right next to the average did worst: prices near the line chop back and forth, which is where [[Whipsaw|whipsaws]] happen. "
         "Being far from the line in either direction was better, but the market mood mattered far more than the stretch.",
         ["50-day moving average", "Mean reversion", "Whipsaw"]),
        ("Findings - Buying near the high", "dd_ath", [-1.01, -0.8, -0.6, -0.4, -0.2, -0.05, 0.001], ["over 80% below the high", "60-80% below", "40-60% below", "20-40% below", "5-20% below", "within 5% of the high"],
         "Distance from all-time high", "how far the coin was below its all-time high at entry",
         "Overall, trades started near an [[All-time high]] won most often, because highs come in strong markets. In bear markets the same trades were the worst: "
         "a price near its high in a bear market is usually a rally that fails.",
         ["All-time high", "Drawdown from high", "Buy after deep crashes"]),
        ("Findings - Momentum at entry", "mom90", [-1.01, -0.5, -0.2, 0, 0.2, 0.5, 1, 1000], ["down over 50%", "down 20-50%", "down 0-20%", "up 0-20%", "up 20-50%", "up 50-100%", "up over 100%"],
         "Last 90 days' return", "the coin's return over the 90 days before entry",
         "Both extremes (after a crash or after a huge run) won more often than quiet middling markets, which were the hardest to trade. "
         "Strong runs paid off mainly in bull markets ([[Momentum]]); after crashes the odds were better in both moods but the median trade still lost.",
         ["Momentum", "Rate of change", "Time-series momentum"]),
        ("Findings - Volatility at entry", "vol30", [0, 0.4, 0.6, 0.8, 1.2, 100], ["under 40% a year", "40-60%", "60-80%", "80-120%", "over 120%"],
         "Last 30 days' volatility", "how wild the coin had been over the 30 days before entry",
         "Calmer markets gave better odds, mostly in bear markets; in bull markets volatility made little difference. Compare agent by agent: [[Findings - Calm and wild markets]].",
         ["Volatility", "Realized volatility", "Low-volatility anomaly"]),
    ]
    for name, col, bins, labs, title, phrase, meaning, related in specs:
        size, won, med, reg = groups(col, bins, labs)
        t = f"| {title} | Trades | Won | Median trade | " + " | ".join(f"Won in {c}" for c in reg.columns) + " |\n|" + "---|" * (4 + len(reg.columns)) + "\n" + \
            "".join(f"| {k} | {int(size[k]):,} | {pc(won[k], 0, False)} | {pc(med[k], 1)} | " + " | ".join(pc(reg.loc[k, c], 0, False) for c in reg.columns) + " |\n" for k in size.index)
        bear = reg["bear"] if "bear" in reg else None
        auto = (f"Won most often: {won.idxmax()} ({pc(won.max(), 0, False)}); least often: {won.idxmin()} ({pc(won.min(), 0, False)})."
                + (f" In bear markets the best group was {bear.idxmax()} ({pc(bear.max(), 0, False)}) and the worst {bear.idxmin()} ({pc(bear.min(), 0, False)})." if bear is not None else ""))
        body = (f"# {name}\n\nAll {tot:,} completed trades in the [[Trade database]] (every crypto agent, setting, add-on and coin), grouped by {phrase}. "
                "Averages are left out because a few early-Bitcoin trades of thousands of percent swamp them; the median and the share that won are robust. "
                f"The groups mix very different agents, so read these as patterns to test, not rules.\n\n{t}\n{auto}\n\n**What it suggests:** {meaning}\n\n"
                f"Related: {links(related)} · [[Trade patterns]] · [[Findings]]")
        write(v / f"{name}.md", fm(type="finding", trades=tot, tags=["finding", "pattern"]) + body)
        out.append(name)
    write(v / "Trade patterns.md", fm(type="index", tags=["finding", "hub"]) + "# Trade patterns\n\nPatterns across all agents in the crypto [[Trade database]], by what the market looked like when each trade started.\n\n"
          + "\n".join(f"- [[{x}]]" for x in out) + "\n\nPer agent: [[Findings]] · Stocks: [[Stock findings]]")
    return db


# ---------------------------------------------------------------- hubs and blocks in other scripts' notes
def block(path, body, tag="stockweb"):
    if not path.exists():
        return
    s = path.read_text(encoding="utf-8")
    blk = f"<!-- {tag} -->\n{body.strip()}\n<!-- /{tag} -->"
    a, b = f"<!-- {tag} -->", f"<!-- /{tag} -->"
    if a in s and b in s:
        new = s[:s.index(a)] + blk + s[s.index(b) + len(b):]
    else:
        new = s.rstrip() + "\n\n" + blk + "\n"
    if new != s:
        path.write_text(new, encoding="utf-8")


def hubs():
    note(S, "Stock market web", {"type": "index", "tags": ["stocks", "hub"]},
         "# Stock market web\n\nThe background knowledge behind the [[Stock brain]]: what the stock agents trade, the history they were tested on, "
         "and what the data says. Numbers are measured from the bot's own price data and rebuilt after each new close.\n\n"
         "- [[Stock sectors]]: the 11 sectors and their funds\n- [[Major companies]]: 50 of the biggest US companies, measured\n"
         "- [[US market events]]: the crises, crashes and rallies since 2006\n- [[Stock market cycles]]: every S&P 500 bull and bear market since 2005\n"
         "- [[Markets and the economy]]: the Fed, rates, inflation, recessions, bonds, gold\n- [[Who's who in stocks]]: the people and institutions\n"
         "- [[Stock findings]]: what 20 years of prices say\n- [[Strategy concepts]]: the ideas behind the agents\n- [[Trade patterns]]: patterns across the 1.24M crypto trades\n\n"
         "Crypto side: [[Coins]] · [[Market cycles]] · [[Market events]] · [[Findings]]")
    block(V / "Home.md", "## Stock market web\n- [[Stock market web]]: sectors, 50 big companies, US market events since 2006, S&P 500 bull and bear markets, "
          "the Fed, rates and recessions, and findings from 20 years of prices\n- [[Strategy concepts]] · [[Trade patterns]] · [[Stock findings]]")
    block(S / "Stock brain.md", "## Background\n[[Stock market web]] · [[Stock sectors]] · [[Major companies]] · [[US market events]] · [[Stock market cycles]] · "
          "[[Markets and the economy]] · [[Stock findings]]")
    block(V / "Lessons" / "Lessons learned.md", "## From the stock data\n" + "\n".join(f"- [[{n}]]" for n in STOCK_LESSONS if (V / "Lessons" / f"{n}.md").exists()))
    block(V / "Concepts" / "Concepts.md", "## Stock and strategy concepts\n" + " · ".join(f"[[{n}]]" for n in K.CONCEPTS) + "\n\nMarkets: [[Markets and the economy]]")
    for a, ls in K.AGENT_LINKS.items():
        block(S / "Agents" / f"{a} (stock agent).md", "## Background\n" + links(ls))
    spy_y = yearly(SPY)
    for y in YEARS:
        p = S / "Years" / f"Stocks in {y}.md"
        evs = events_in_year(y)
        cyc = cycles_in(f"{y}-01-01", f"{y}-12-31")
        lines = ["## What happened"]
        lines.append(f"- S&P 500 (SPY, with dividends): {pc(spy_y.get(y, np.nan), 1)}" + (" so far" if y == LAST.year else ""))
        if evs:
            lines.append("- Events: " + links(evs))
        if cyc:
            lines.append("- Market: " + links([c["name"] for c in cyc]))
        sec = {n: v.get(y) for n, v in SECTOR_YEARS.items() if v.get(y) is not None}
        if sec:
            bs, ws = max(sec, key=sec.get), min(sec, key=sec.get)
            lines.append(f"- Best sector [[{bs}]] {pc(sec[bs])}, worst [[{ws}]] {pc(sec[ws])}")
        cy = {t: v.get(y) for t, v in CO_YEARS.items() if v.get(y) is not None and PX[t].loc[f"{y}-01-01":f"{y}-01-31"].notna().any()}
        if cy:
            srt = sorted(cy, key=cy.get)
            lines.append("- Best big companies: " + ", ".join(f"{co(t)} {pc(cy[t])}" for t in srt[::-1][:3]) + "; worst: " + ", ".join(f"{co(t)} {pc(cy[t])}" for t in srt[:3]))
        fed = [f"{lab.lower()} ({what})" for lab, a, b, what in K.RATE_CYCLES if pd.Timestamp(a).year <= y <= pd.Timestamp(b).year]
        if fed:
            lines.append(f"- [[Federal Reserve|Fed]]: " + "; ".join(fed))
        if y in (2007, 2008, 2009, 2020):
            lines.append("- [[Recession]] year")
        block(p, "\n".join(lines))
    g = V / ".obsidian" / "graph.json"
    if g.exists():
        j = json.loads(g.read_text(encoding="utf-8"))
        have = {x["query"] for x in j["colorGroups"]}
        changed = False
        for q, rgb in (("path:Stocks", 3381759),):
            if q not in have:
                j["colorGroups"].insert(0, {"query": q, "color": {"a": 1, "rgb": rgb}}); changed = True
        if changed:
            g.write_text(json.dumps(j, indent=2), encoding="utf-8")


STOCK_LESSONS = ["Lesson - Bonds stopped hedging stocks in 2022", "Lesson - Calm stocks paid best per unit of risk",
                 "Lesson - Trend rules buy smaller drops, not more return"]
OWNED = ["Sectors", "Companies", "Events", "Cycles", "Macro", "Who", "Findings"]


def prune():
    """These folders belong to this script: drop notes it no longer writes (e.g. a renamed cycle)."""
    keep = set(written)
    for d in OWNED:
        for p in (S / d).glob("*.md"):
            if p not in keep:
                p.unlink()


def check_links():
    names = {p.stem for p in V.rglob("*.md")} | {p.stem for p in V.rglob("*.base")}
    stems = {}
    for p in V.rglob("*.md"):
        if ".obsidian" not in p.parts:
            stems.setdefault(p.stem, []).append(p)
    dup = {k: v for k, v in stems.items() if len(v) > 1 and any(x in written for x in v)}
    bad = {}
    for p in set(written):
        for m in re.findall(r"\[\[([^\]|#\\]+)", p.read_text(encoding="utf-8")):
            if m not in names:
                bad.setdefault(m, []).append(p.stem)
    return bad, dup


def main():
    sector_notes(); company_notes(); event_notes(); cycle_notes()
    macro_notes(); people_notes(); concept_notes()
    findings(); trade_patterns(); hubs(); prune()
    bad, dup = check_links()
    print(f"stocks_web: {len(set(written))} notes; {len(bad)} unresolved link targets; {len(dup)} duplicate names")
    for k, v in sorted(bad.items()):
        print(f"  [[{k}]] <- {v[:3]}")
    for k, v in dup.items():
        print("  duplicate:", k, [str(x.relative_to(V)) for x in v])


if __name__ == "__main__":
    main()
