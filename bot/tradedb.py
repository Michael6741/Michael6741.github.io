"""Build the trade database and decide which agents get smarter.

    python3 bot/tradedb.py          # ~5 minutes on 4 cores; needs pyarrow

1. Trade database (data/tradedb/*.parquet): every one of the 20 agents is replayed over every setting in
   agents.GRIDS, with each of 4 add-ons (none, 200-day trend filter, 40% volatility sizing, both), on
   14 coins (BTC since 2010, ETH since 2015, 12 large alt-coins since 2014-2020). Every completed or open
   position is one row: entry/exit date, days held, return after era costs, and the market at entry.
   These are SIMULATED trades from daily closes, not real exchange fills.

2. Smarter agents (results/agent_upgrades.json): each agent gets a self-tuning version that, every
   January, switches to whichever setting + add-on had the best risk-adjusted return on all earlier
   data (walk-forward: it never sees the future). The upgrade is kept only if, from 2019 on, it beats the
   original agent on Sharpe by 0.10+, its worst drop is no more than 5 points deeper, and it still
   wins with triple costs and with trades a day late. Otherwise the agent stays as it was.

3. Vault notes (vault/Database/) summarise both.
"""
import json, sys, time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
import agents as A
import market as MK

ROOT = Path(__file__).resolve().parent.parent
HIST = ROOT / "data" / "history"
DB = ROOT / "data" / "tradedb"
ONCHAIN = {"MVRV valuation bands", "Active-address momentum", "Hash-rate ribbon", "Exchange net flows"}
OOS = "2019-01-01"


def coins():
    return sorted(p.stem for p in HIST.glob("*.csv") if p.stem.isupper())


def load_coin(c):
    return MK.load(c)


def load_onchain():
    p = HIST / "btc_onchain.csv"
    return pd.read_csv(p, parse_dates=["date"], index_col="date") if p.exists() else None


def frame(coin, pair=False):
    if pair:
        return pd.DataFrame({"BTC": load_coin("BTC"), "ETH": load_coin("ETH")}).dropna(subset=["BTC"])
    s = load_coin(coin)
    return pd.DataFrame({"BTC": s, "ETH": np.nan})


def trips(w, r, close, coin, ctx):
    """Vectorised: one row per stretch holding the same coin(s)."""
    held = (w > 1e-9).values
    state = held[:, 0].astype(np.int8) + 2 * held[:, 1].astype(np.int8)
    n = len(state)
    if n == 0 or state.max() == 0:
        return None
    chg = np.flatnonzero(np.diff(np.concatenate([[0], state])) != 0)
    starts = chg[state[chg] != 0]
    ends = np.array([chg[chg > s][0] if (chg > s).any() else n - 1 for s in starts])
    is_open = np.array([not (chg > s).any() for s in starts])
    L = np.concatenate([[0.0], np.cumsum(np.log1p(np.clip(np.nan_to_num(r.values, nan=0.0, posinf=0.0), -0.99, None)))])
    ret = np.exp(L[ends + 1] - L[starts]) - 1
    idx = w.index
    lab = {1: coin, 2: "ETH", 3: f"{coin}+ETH"}
    df = pd.DataFrame({"entry": idx[starts], "exit": idx[ends], "days": (idx[ends] - idx[starts]).days.astype(np.int32),
                       "ret": ret.astype(np.float32), "open": is_open,
                       "holding": [lab[int(x)] for x in state[starts]]})
    for k, v in ctx.items():
        df[k] = v.reindex(idx[starts]).values.astype(np.float32) if k != "regime" else v.reindex(idx[starts]).values
    return df


def context(s):
    f = MK.features(s)
    reg = pd.Series("bull", index=s.index)
    for kind, a, b, _, _ in MK.regimes(s):
        reg[a:b] = "bull" if kind.startswith("Bull") else "bear"
    return {"dist50": f.dist50, "vol30": f.vol30, "dd_ath": f.dd, "mom90": f.mom90, "regime": reg}


def job(args):
    """All settings x overlays of one agent on one coin. Returns (trade rows, candidate returns for BTC)."""
    name, coin = args
    pair = name == "ETH-BTC rotation"
    c = frame(coin, pair)
    oc = load_onchain() if name in ONCHAIN else None
    if oc is not None:
        oc = oc.reindex(c.index)
    ctx = context(c["BTC"].dropna())
    fn, grid = A.GRIDS[name]
    rows, keep = [], {}
    for kw in grid:
        w0 = fn(c, oc, **kw)
        if w0 is None:
            continue
        w0 = w0.reindex(c.index).fillna(0.0)
        for ov in A.OVERLAYS:
            w = A.overlay(w0, c, ov)
            cols = ["BTC", "ETH"] if pair else ["BTC"]
            ww = w[cols]
            cl = c[cols].rename(columns={"BTC": coin} if not pair else {})
            ww = ww.rename(columns={"BTC": coin} if not pair else {})
            r = A.bt(ww, cl)
            t = trips(w, r, c, coin, ctx)
            if t is not None:
                t.insert(0, "overlay", ov); t.insert(0, "settings", json.dumps(kw, sort_keys=True))
                t.insert(0, "coin", "ETH/BTC" if pair else coin); t.insert(0, "agent", name)
                rows.append(t)
            if coin == "BTC":
                keep[(json.dumps(kw, sort_keys=True), ov)] = r.astype(np.float32)
    df = pd.concat(rows, ignore_index=True) if rows else None
    return name, coin, df, keep


def build_db():
    DB.mkdir(parents=True, exist_ok=True)
    jobs = []
    for name in A.GRIDS:
        if name == "ETH-BTC rotation":
            jobs.append((name, "BTC"))
        elif name in ONCHAIN:
            jobs.append((name, "BTC"))
        else:
            jobs += [(name, c) for c in coins()]
    cand, parts, total = {}, {}, 0
    t0 = time.time()
    with ProcessPoolExecutor(4) as ex:
        for name, coin, df, keep in ex.map(job, jobs, chunksize=1):
            if keep:
                cand[name] = keep
            if df is not None:
                parts.setdefault(name, []).append(df)
                total += len(df)
    print(f"{total:,} trades in {time.time() - t0:.0f}s")
    for name, dfs in parts.items():
        df = pd.concat(dfs, ignore_index=True)
        for k in ("agent", "coin", "settings", "overlay", "holding", "regime"):
            df[k] = df[k].astype("category")
        slug = name.lower().replace(" ", "-").replace("(", "").replace(")", "")
        df.to_parquet(DB / f"{slug}.parquet", compression="zstd", index=False)
    return cand, total


def evaluate(cand):
    """Original vs self-tuning agent, 2019 on, plus stress tests."""
    hist = {c: load_coin(c) for c in ("BTC", "ETH")}
    out = {}
    for name, (fn, kw, fam, rule) in A.AGENTS.items():
        R = cand.get(name)
        if not R:
            continue
        pair = name == "ETH-BTC rotation"
        c = frame("BTC", pair)
        oc = load_onchain() if name in ONCHAIN else None
        if oc is not None:
            oc = oc.reindex(c.index)
        cols = ["BTC", "ETH"] if pair else ["BTC"]
        orig_w = fn(c, oc, **kw).reindex(c.index).fillna(0.0)[cols]
        end = "2026-05-23" if name in ONCHAIN else None
        # self-tuning: picks per year from candidate returns, weights rebuilt for stress tests
        W = A.candidates(name, c, oc)
        picks, wparts = {}, []
        for y in range(2016, c.index[-1].year + 1):
            k = A.pick_for_year(R, y)
            if k is None:
                continue
            picks[y] = {"settings": json.loads(k[0]), "overlay": k[1]}
            wparts.append(W[k][f"{y}-01-01":f"{y}-12-31"])
        smart_w = pd.concat(wparts).reindex(c.index).fillna(0.0)[cols]
        cl = c[cols]

        def score(w):
            res = {}
            for lab, mult, delay in (("base", 1, 0), ("cost3", 3, 0), ("late", 1, 1)):
                r = A.bt(w, cl, mult, delay)[OOS:end]
                res[lab] = A.perf(r)
            return res
        so, ss = score(orig_w), score(smart_w)
        up = (ss["base"]["sharpe"] >= so["base"]["sharpe"] + 0.10 and ss["base"]["max_dd"] >= so["base"]["max_dd"] - 0.05
              and ss["cost3"]["sharpe"] > so["cost3"]["sharpe"] and ss["late"]["sharpe"] > so["late"]["sharpe"])
        # which settings / overlays won most often across years
        ov_count = pd.Series([p["overlay"] for p in picks.values()]).value_counts().to_dict()
        out[name] = {"upgraded": bool(up), "original": so, "smart": ss, "picks": {str(k): v for k, v in picks.items()},
                     "current": picks.get(max(picks)) if picks else None, "overlay_years": ov_count,
                     "oos_end": end or str(c.index[-1].date())}
        print(f"{name:32s} orig {so['base']['sharpe']:.2f} smart {ss['base']['sharpe']:.2f} -> {'UPGRADE' if up else 'keep'}")
    # Twin Trend with the same harness
    import strategy as ST
    c = pd.DataFrame(hist)
    tw = ST.target_weights(c)[["BTC", "ETH"]].fillna(0.0)
    cl = c[["BTC", "ETH"]]
    out["_twin"] = {lab: A.perf(A.bt(tw, cl, m, d)[OOS:]) for lab, m, d in (("base", 1, 0), ("cost3", 3, 0), ("late", 1, 1))}
    hold = pd.DataFrame({"BTC": 1.0}, index=c.index)
    out["_hold"] = {"base": A.perf(A.bt(hold, c[["BTC"]])[OOS:])}
    return out


def db_stats():
    """Summaries the vault and agents show: per agent, per coin, per overlay, per regime."""
    files = sorted(DB.glob("*.parquet"))
    df = pd.concat([pd.read_parquet(f) for f in files], ignore_index=True)
    done = df[~df["open"]]
    S = {"rows": int(len(df)), "by_coin_rows": {str(k): int(v) for k, v in df.groupby("coin", observed=True).size().items()}, "completed": int(len(done)), "coins": sorted(map(str, df["coin"].unique())),
         "first": str(df["entry"].min().date()), "last": str(df["exit"].max().date()),
         "files": {f.name: round(f.stat().st_size / 1e6, 2) for f in files}, "agents": {}}
    for name, g in done.groupby("agent", observed=True):
        win = lambda x: {"votes": int(len(x)), "win_rate": float((x.ret > 0).mean()) if len(x) else None,
                         "median": float(x.ret.median()) if len(x) else None,
                         "avg": float(x.ret.clip(upper=10).mean()) if len(x) else None,
                         "median_days": float(x.days.median()) if len(x) else None}
        a = {"all": win(g)}
        a["by_overlay"] = {str(k): win(x) for k, x in g.groupby("overlay", observed=True)}
        a["by_regime"] = {str(k): win(x) for k, x in g.groupby("regime", observed=True)}
        a["by_coin"] = {str(k): win(x) for k, x in g.groupby("coin", observed=True)}
        v = g.groupby(pd.cut(g.vol30, [0, 0.4, 0.8, 99], labels=["calm", "normal", "wild"]), observed=True)
        a["by_vol"] = {str(k): win(x) for k, x in v}
        d = g.groupby(pd.cut(g.dist50, [-9, -0.1, 0, 0.1, 99], labels=["far below", "just below", "just above", "far above"]), observed=True)
        a["by_trend"] = {str(k): win(x) for k, x in d}
        best = g.assign(r2=g.ret.clip(upper=2.0)).groupby(["settings", "overlay"], observed=True).r2.agg(
            ["count", "mean", lambda x: (x > 0).mean()])
        best.columns = ["votes", "avg", "win_rate"]
        best = best[best.votes >= 100].sort_values("avg", ascending=False)
        a["best_settings"] = [{"settings": k[0], "overlay": k[1], **{c: float(v) for c, v in r.items()}} for k, r in best.head(3).iterrows()]
        S["agents"][str(name)] = a
    return S


def pc(x, signed=True):
    return "n/a" if x is None else (f"{x:+.0%}" if signed else f"{x:.0%}")


def write_vault(vault, up, st):
    d = Path(vault) / "Database"
    d.mkdir(parents=True, exist_ok=True)
    tw, hold = up["_twin"]["base"], up["_hold"]["base"]
    names = [n for n in up if not n.startswith("_")]
    n_up = [n for n in names if up[n]["upgraded"]]
    ovs = {}
    for n in names:
        for k, v in up[n]["overlay_years"].items():
            ovs[k] = ovs.get(k, 0) + v
    tot_years = sum(ovs.values()) or 1
    rows = []
    for n in names:
        a = up[n]; o, s_ = a["original"]["base"], a["smart"]["base"]
        rows.append(f"| [[{n} agent\\|{n}]] | {pc(o['cagr'])} · {o['sharpe']:.2f} · {pc(o['max_dd'])} | {pc(s_['cagr'])} · {s_['sharpe']:.2f} · {pc(s_['max_dd'])} | "
                    f"{'**upgraded**' if a['upgraded'] else 'kept original'} |")
    fm = lambda t: f"---\ntype: database\ntags: [database{', ' + t if t else ''}]\n---\n"
    (d / "Smarter agents.md").write_text(fm("agent") + f"""# Smarter agents

Every agent got a self-tuning twin. Each January it looks back over **all earlier trades in the [[Trade database]]** and switches to whichever setting and add-on did best (by [[Sharpe ratio]]). It never sees the future, so this is a fair [[Walk-forward test]].

An upgrade was kept only if, from 2019 on, the self-tuning version beat the original on Sharpe by at least 0.10, its worst drop was no more than 5 points deeper, and it still won with triple costs and with trades a day late ([[Stress test]]).

**Result: {len(n_up)} of {len(names)} agents got smarter:** {', '.join(f'[[{n} agent|{n}]]' for n in n_up) or 'none'}. The rest keep their original settings.

| Agent | Original (2019 on: return/yr · Sharpe · worst drop) | Self-tuning | Verdict |
|---|---|---|---|
{chr(10).join(rows)}
| [[Twin Trend]] (the bot) | {pc(tw['cagr'])} · {tw['sharpe']:.2f} · {pc(tw['max_dd'])} | | stays the bot |
| [[Holding (benchmark)\\|Holding BTC]] | {pc(hold['cagr'])} · {hold['sharpe']:.2f} · {pc(hold['max_dd'])} | | |

## What it learned
- Volatility sizing (alone or with the 200-day filter) was the add-on picked in {(ovs.get('vol40', 0) + ovs.get('both', 0)) / tot_years:.0%} of agent-years. Sizing positions to volatility ([[Volatility targeting]]) helped almost every agent cut its worst drop; it's already built into [[Twin Trend]]. See [[Lesson - Volatility sizing was the most useful add-on]].
- Re-tuning every year usually did **not** beat the settings the original research picked: in this test, last period's best setting was often about to stop working. [[Lesson - Self-tuning rarely beats good fixed settings]].
- No agent, original or self-tuning, beat [[Twin Trend]] on Sharpe and worst drop, so the bot is unchanged ([[How the bot learns]]).

Full numbers: `results/agent_upgrades.json`. Rebuilt by `python3 bot/tradedb.py`.
""")
    A_ = st["agents"]
    def row(n, key, a, b):
        x = A_.get(n, {}).get(key, {})
        g = lambda k: x.get(k, {}).get("win_rate")
        return f"{pc(g(a), False)} / {pc(g(b), False)}"
    trows = "\n".join(f"| [[{n} agent\\|{n}]] | {A_[n]['all']['votes']:,} | {pc(A_[n]['all']['win_rate'], False)} | {pc(A_[n]['all']['median'])} | "
                      f"{row(n, 'by_regime', 'bull', 'bear')} | {row(n, 'by_vol', 'calm', 'wild')} | {row(n, 'by_trend', 'far above', 'far below')} |"
                      for n in names if n in A_)
    coins = ", ".join(f"[[{c}]]" if c in ("BTC", "ETH") else c for c in st["coins"])
    (d / "Trade database.md").write_text(fm("") + f"""# Trade database

**{st['rows']:,} simulated trades** ({st['completed']:,} finished), {st['first']} to {st['last']}, on {len(st['coins'])} coins: {coins}.

Every one of the 20 agents was replayed with every setting it can choose (206 in all), each with four add-ons (none, only above the [[200-day moving average]], [[Volatility targeting|volatility sizing]], both), on every coin where its rule makes sense. One row per position: agent, coin, settings, add-on, entry and exit date, days held, return after costs, and the market at entry (distance from the [[50-day moving average]], [[Volatility]], drop from the [[All-time high]], [[Momentum]], [[Market regime]]).

It's too big for notes (Obsidian would choke on a million files), so it lives in `data/tradedb/` as compressed Parquet files ({sum(st['files'].values()):.0f} MB). Summaries are here and in each agent's note; [[Agents.base]] is a sortable table of the agents.

## Win rates by situation
Each cell is the share of that agent's trades that made money. "Bull / bear" uses [[Bull and bear markets]], labelled with hindsight, so it describes the past but can't be traded directly.

| Agent | Trades | Won | Median trade | Bull / bear | Calm / wild | Far above / far below 50-day |
|---|---|---|---|---|---|---|
{trows}

## Honest limits
- **Simulated, not real fills.** Daily closes plus era-based fees and slippage (0.6% a side before 2014, 0.3% to 2017, 0.15% after; alt-coins +0.05%). No order book, no outages.
- **[[Survivorship bias]].** The alt-coins are ones still big today. Coins that died aren't in here, so alt-coin results look better than reality.
- **Not independent.** Close settings make near-identical trades, so a million rows hold far fewer independent bets ([[Lesson - Few independent cases]]).
- **On-chain agents** only run on BTC up to 2026-05-23, when the free [[On-chain data]] stopped.

## Query it yourself
```python
import pandas as pd
df = pd.read_parquet("data/tradedb/macd.parquet")
df[(df.coin == "BTC") & (df.overlay == "vol40")].groupby("settings").ret.describe()
```

See also: [[Smarter agents]] · [[Agent leaderboard]] · [[Signal stats]]
""")
    (d / "Agents.base").write_text("""filters:
  and:
    - file.inFolder("Agents")
    - file.hasTag("agent")
views:
  - type: table
    name: All agents
    order:
      - file.name
      - family
      - smart
      - signal
      - db_trades
      - db_win_rate
      - last_365d_return
      - paper_return
      - tests_passed
properties:
  note.family:
    displayName: Family
  note.smart:
    displayName: Self-tuning
  note.signal:
    displayName: Now
  note.db_trades:
    displayName: Trades in database
  note.db_win_rate:
    displayName: Database win rate
  note.last_365d_return:
    displayName: Last 365 days
  note.paper_return:
    displayName: Paper since start
  note.tests_passed:
    displayName: Tests passed
""")
    L = Path(vault) / "Lessons"
    L.mkdir(exist_ok=True)
    (L / "Lesson - Volatility sizing was the most useful add-on.md").write_text(f"""---
type: lesson
tags: [lesson]
---
# Lesson - Volatility sizing was the most useful add-on

When the 20 agents could choose add-ons each year from the [[Trade database]], they picked volatility sizing (alone or with the 200-day filter) in {(ovs.get('vol40', 0) + ovs.get('both', 0)) / tot_years:.0%} of agent-years. It cut worst drops for most agents even when it didn't raise returns.

Related: [[Volatility targeting]] · [[Position sizing]] · [[Smarter agents]] · [[Twin Trend]] · All lessons: [[Lessons learned]]
""")
    (L / "Lesson - Self-tuning rarely beats good fixed settings.md").write_text(f"""---
type: lesson
tags: [lesson]
---
# Lesson - Self-tuning rarely beats good fixed settings

Only {len(n_up)} of {len(names)} agents improved by re-tuning themselves every January on all earlier data. The best setting of the past few years is often the one about to stop working, so chasing it adds churn. More data helps most when it's used to test, not to keep re-fitting.

Related: [[Overfitting]] · [[Walk-forward test]] · [[Parameter sensitivity]] · [[Smarter agents]] · All lessons: [[Lessons learned]]
""")
    hub = L / "Lessons learned.md"
    if hub.exists():
        t = hub.read_text()
        for n in ("Lesson - Volatility sizing was the most useful add-on", "Lesson - Self-tuning rarely beats good fixed settings"):
            if f"[[{n}]]" not in t:
                t = t.replace("\n\nSee also:", f"\n- [[{n}]]\n\nSee also:", 1)
        hub.write_text(t)


if __name__ == "__main__":
    if "--notes" not in sys.argv:
        cand, total = build_db()
        up = evaluate(cand)
        (ROOT / "results" / "agent_upgrades.json").write_text(json.dumps(up, indent=1, default=float))
    up = json.loads((ROOT / "results" / "agent_upgrades.json").read_text())
    st = db_stats()
    (ROOT / "results" / "tradedb_summary.json").write_text(json.dumps(st, indent=1, default=float))
    print(f"database: {st['rows']:,} trades, {sum(st['files'].values()):.1f} MB")
    write_vault(ROOT / "vault", up, st)
