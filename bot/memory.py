"""The bot's memory: an Obsidian vault of plain markdown notes in vault/.

paper.py calls this module on every run. It:
  - writes one Journal note per daily close (what the bot saw, what it decided, and why)
  - writes one Trades note per fill (signal, prices, costs) and links it to the journal
  - rebuilds "Memory/Trade memory.md": every past trade replayed into positions, profit or loss
    per completed ride, whipsaws, fees, live drawdown vs the backtest, and review flags
  - reads "Rules/Controls.md" for a pause switch you can flip from Obsidian

What memory may and may not do (on purpose):
  - It can STOP the bot (pause switch) and it RAISES FLAGS for a human review.
  - It never changes the strategy's settings or targets. A new idea only reaches the bot after a
    review shows it beats Twin Trend in the same stress tests (see Rules/How the bot learns.md).
"""
import json, re
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd

# Backtest expectations the live account is compared against (results/summary.json, 2022 on).
EXPECT = {"max_dd": -0.28, "worst_stress_dd": -0.36, "trades_per_year": 12}
WHIPSAW_DAYS = 10


def _fm(d):
    """YAML frontmatter Obsidian shows as note properties."""
    out = ["---"]
    for k, v in d.items():
        if isinstance(v, (list, tuple)):
            out.append(f"{k}:")
            out += [f"  - \"{x}\"" if isinstance(x, str) else f"  - {x}" for x in v]
        elif isinstance(v, bool):
            out.append(f"{k}: {'true' if v else 'false'}")
        elif isinstance(v, str):
            out.append(f"{k}: \"{v}\"")
        else:
            out.append(f"{k}: {v}")
    return "\n".join(out + ["---", ""])


def _money(x):
    return f"-${-x:,.2f}" if x < 0 else f"${x:,.2f}"


def _pct(x, signed=True):
    return f"{x:+.1%}" if signed else f"{x:.1%}"


def read_controls(vault):
    """Settings Mikey can change in Obsidian. Only ones that make the bot do LESS are honored."""
    p = Path(vault) / "Rules" / "Controls.md"
    ctl = {"paused": False}
    if p.exists():
        m = re.match(r"^---\n(.*?)\n---", p.read_text(), re.S)
        if m:
            for line in m.group(1).splitlines():
                k, _, v = line.partition(":")
                if k.strip() == "paused":
                    ctl["paused"] = v.strip().strip('"').lower() in ("true", "yes", "1")
    return ctl


def signals(close, target, px, params):
    """Plain facts behind today's decision, per coin."""
    n = params["lengths"][0]
    out = {}
    for c in target.index:
        s = close[c]
        sma = float(s.rolling(n).mean().iloc[-1])
        vol = float(s.pct_change(fill_method=None).ewm(span=30).std().iloc[-1] * (365 ** 0.5))
        out[c] = {"close": float(s.iloc[-1]), "sma": sma, "above_sma": bool(s.iloc[-1] > sma),
                  "dist_sma": float(s.iloc[-1] / sma - 1), "vol30": vol, "price": float(px[c]),
                  "target": float(target[c])}
    if "ETH" in close and "BTC" in close:
        r = close["ETH"] / close["BTC"]
        out["_tilt"] = "ETH" if r.iloc[-1] > r.rolling(50).mean().iloc[-1] else "BTC"
    return out


def _reason(sig, gap, band, traded, paused, already):
    if already:
        return "Decision for this close was already made earlier today; this run only re-priced the account."
    if paused:
        return "Paused from Rules/Controls.md, so no trades were placed."
    parts = []
    for c, s in sig.items():
        if c.startswith("_"):
            continue
        trend = "above" if s["above_sma"] else "below"
        parts.append(f"{c} closed {trend} its 50-day average ({_pct(s['dist_sma'])})")
    why = "; ".join(parts) + "."
    if traded:
        return f"{why} Target moved {gap:.0%} from the current mix, more than the {band:.0%} fee guard, so it rebalanced."
    if all(s["target"] < 1e-9 for c, s in sig.items() if not c.startswith("_")) and gap < 1e-9:
        return f"{why} Twin Trend wants all cash and the account is already in cash, so nothing to do."
    return f"{why} Target is only {gap:.0%} away from the current mix (fee guard {band:.0%}), so it held."


def _concepts(sig, market, traded, paused):
    """Links from a day's note into the vault's concept, regime and event notes (the graph)."""
    coins = [c for c in sig if not c.startswith("_")]
    links = ["[[Daily close]]", "[[50-day moving average]]", "[[Trend following]]", "[[Volatility targeting]]", "[[Strength tilt]]"]
    links += [f"[[{c}]]" for c in coins]
    links.append("[[Rebalancing]]" if traded else "[[Fee guard]]")
    if all(sig[c]["target"] < 1e-9 for c in coins):
        links.append("[[Cash as a position]]")
    if paused:
        links.append("[[Controls]]")
    market = market or {}
    regs = {(market.get(c) or {}).get("regime") for c in coins} - {None}
    links += ["[[Bull market]]" if r == "bull" else "[[Bear market]]" for r in sorted(regs)]
    for c in coins:
        ev = (market.get(c) or {}).get("event")
        for e in (ev.split(", ") if ev else []):
            if e not in links:
                links.append(e)
    if any((market.get(c) or {}).get("analogs") for c in coins):
        links.append("[[Similar past markets]]")
    if market.get("fear_greed"):
        links.append("[[Fear and Greed index]]")
    return links


def record_decision(vault, close_day, sig, gap, band, trades, value, cash, paused, already, context="", market=None):
    """Journal note per close + one note per trade. Returns names of new trade notes."""
    links = _concepts(sig, market, bool(trades), paused)
    regime_tag = [f"{(market or {}).get(c, {}).get('regime')}-market" for c in sig
                  if not c.startswith("_") and (market or {}).get(c, {}).get("regime")]
    vault = Path(vault)
    if already:
        return []
    (vault / "Journal").mkdir(parents=True, exist_ok=True)
    (vault / "Trades").mkdir(parents=True, exist_ok=True)
    names = []
    for t in trades:
        name = f"{close_day} {t['coin']} {t['side']}"
        s = sig[t["coin"]]
        body = _fm({"type": "trade", "date": close_day, "coin": t["coin"], "side": t["side"],
                    "qty": round(t["qty"], 8), "price": round(t["price"], 2), "fill_price": round(t["fill_price"], 2),
                    "usd": round(t["usd"], 2), "cost_usd": round(abs(t["fill_price"] - t["price"]) * t["qty"], 2),
                    "above_sma": s["above_sma"], "dist_sma": round(s["dist_sma"], 4), "vol30": round(s["vol30"], 4),
                    "target_weight": round(s["target"], 4), "tilt": sig.get("_tilt", ""),
                    "strategy": "[[Twin Trend]]", "outcome": "open",
                    "tags": ["trade", t["coin"].lower(), t["side"].lower()] + sorted(set(regime_tag))})
        body += (f"# {t['side']} {t['qty']:.6f} {t['coin']} at {_money(t['fill_price'])}\n\n"
                 f"Paper trade on the {close_day} daily close, worth {_money(t['usd'])} "
                 f"(fees and slippage about {_money(abs(t['fill_price'] - t['price']) * t['qty'])}).\n\n"
                 f"**Why:** {t['coin']} was {'above' if s['above_sma'] else 'below'} its 50-day average "
                 f"by {_pct(s['dist_sma'])}, 30-day volatility {s['vol30']:.0%}/yr, so [[Twin Trend]] wanted "
                 f"{s['target']:.0%} of the account in {t['coin']}. Tilt favored {sig.get('_tilt', '?')}.\n\n"
                 f"Day: [[{close_day}]] · Results so far: [[Trade memory]]\n\n"
                 f"Concepts: [[{t['coin']}]] · [[Trend following]] · [[50-day moving average]] · [[Position sizing]] · "
                 f"[[Volatility targeting]] · [[Strength tilt]] · [[Trading costs]] · [[Slippage]] · "
                 + " · ".join(l for l in links if "market]]" in l or l.startswith("[[20") or "(" in l) + "\n")
        (vault / "Trades" / f"{name}.md").write_text(body)
        names.append(name)
    reason = _reason(sig, gap, band, bool(trades), paused, already)
    coins = [c for c in sig if not c.startswith("_")]
    j = _fm({"type": "journal", "date": close_day, "traded": bool(trades), "paused": paused,
             "gap": round(gap, 4), "portfolio_usd": round(value, 2), "cash_usd": round(cash, 2),
             **{f"{c}_close": round(sig[c]["close"], 2) for c in coins},
             **{f"{c}_target": round(sig[c]["target"], 4) for c in coins},
             "tags": ["journal"] + sorted(set(regime_tag)) + (["traded"] if trades else [])})
    rows = "\n".join(f"| {c} | {_money(sig[c]['close'])} | {_money(sig[c]['sma'])} | {_pct(sig[c]['dist_sma'])} "
                     f"| {sig[c]['vol30']:.0%} | {sig[c]['target']:.0%} |" for c in coins)
    j += (f"# {close_day}\n\n{reason}\n\n"
          f"| Coin | Close | 50-day avg | Distance | Volatility | Target |\n|---|---|---|---|---|---|\n{rows}\n\n"
          f"Account after the decision: {_money(value)} ({_money(cash)} cash). Tilt: {sig.get('_tilt', '?')}.\n\n"
          + (f"**History says:** {context} Context only, see [[Market now]].\n\n" if context else "")
          + ("Trades: " + ", ".join(f"[[{n}]]" for n in names) + "\n\n" if names else "")
          + "Strategy: [[Twin Trend]] · Memory: [[Trade memory]] · Previous day: "
          + f"[[{(pd.Timestamp(close_day) - pd.Timedelta(days=1)).strftime('%Y-%m-%d')}]]\n\n"
          + "Concepts: " + " · ".join(links) + "\n")
    (vault / "Journal" / f"{close_day}.md").write_text(j)
    return names


def replay(trades):
    """Replay fills into per-coin 'rides' (flat -> holding -> flat). Returns closed and open rides."""
    rides, open_r = [], {}
    for t in trades.itertuples():
        r = open_r.setdefault(t.coin, {"coin": t.coin, "start": t.time, "units": 0.0, "spent": 0.0,
                                       "got": 0.0, "fills": 0, "costs": 0.0})
        r["fills"] += 1
        r["costs"] += abs(t.fill_price - t.price) * t.qty
        if t.side == "BUY":
            r["units"] += t.qty; r["spent"] += t.usd
        else:
            r["units"] -= t.qty; r["got"] += t.usd
        if r["units"] <= 1e-9:
            r["end"] = t.time
            r["pnl"] = r["got"] - r["spent"]
            r["ret"] = r["pnl"] / r["spent"] if r["spent"] else 0.0
            r["days"] = (t.time - r["start"]).total_seconds() / 86400
            rides.append(r); del open_r[t.coin]
    return rides, open_r


def update_memory(vault, paper_dir, px, value, start_capital, started, paused):
    """Rebuild Memory/Trade memory.md from the paper account. Returns a summary dict for the dashboard."""
    vault, paper_dir = Path(vault), Path(paper_dir)
    (vault / "Memory").mkdir(parents=True, exist_ok=True)
    tf, ef = paper_dir / "trades.csv", paper_dir / "equity.csv"
    trades = pd.read_csv(tf, parse_dates=["time"]) if tf.exists() else pd.DataFrame(
        columns=["time", "coin", "side", "qty", "price", "fill_price", "usd"])
    rides, open_r = replay(trades)
    eq = pd.read_csv(ef, parse_dates=["time"]) if ef.exists() else pd.DataFrame()

    # live drawdown and buy-and-hold comparison since the paper account started
    dd = 0.0; hold_ret = None
    if len(eq):
        v = eq["portfolio_usd"]
        dd = float((v / v.cummax() - 1).min())
        first = eq.iloc[0]
        cols = [c for c in eq.columns if c.endswith("_price")]
        if cols:
            hold_ret = sum(px[c[:-6]] / first[c] for c in cols) / len(cols) - 1   # 50/50 BTC+ETH held
    days_live = max((datetime.now(timezone.utc) - pd.Timestamp(started).to_pydatetime()).days, 0) if started else 0
    wins = [r for r in rides if r["pnl"] > 0]
    whips = [r for r in rides if r["pnl"] <= 0 and r["days"] < WHIPSAW_DAYS]
    costs = float((trades["fill_price"] - trades["price"]).abs().mul(trades["qty"]).sum()) if len(trades) else 0.0
    ret = value / start_capital - 1
    ideas = sorted(p.stem for p in (vault / "Ideas").glob("*.md")
                   if re.search(r"^status:\s*\"?inbox", p.read_text(), re.M)) if (vault / "Ideas").exists() else []

    flags = []
    if dd < EXPECT["worst_stress_dd"]:
        flags.append(f"Drawdown {dd:.0%} is worse than any stress test ({EXPECT['worst_stress_dd']:.0%}). Review before trusting the bot further.")
    elif dd < EXPECT["max_dd"]:
        flags.append(f"Drawdown {dd:.0%} is past the backtest's worst ({EXPECT['max_dd']:.0%}) but inside the stress tests.")
    if len(whips) >= 3 and len(whips) / max(len(rides), 1) > 0.5:
        flags.append(f"{len(whips)} of {len(rides)} rides were quick losses (whipsaws). Choppy market; check the trend filter.")
    if days_live >= 60 and len(trades) / (days_live / 365) > EXPECT["trades_per_year"] * 3:
        flags.append("Trading about 3x more often than the backtest. Costs will bite.")
    if ideas:
        flags.append(f"{len(ideas)} idea(s) waiting for review in the Ideas inbox.")
    if paused:
        flags.append("Bot is paused from Rules/Controls.md.")

    summary = {"days_live": days_live, "return": ret, "hold_return": hold_ret, "max_dd": dd,
               "fills": int(len(trades)), "rides_closed": len(rides), "wins": len(wins), "whipsaws": len(whips),
               "realized_pnl": sum(r["pnl"] for r in rides), "costs": costs, "open": sorted(open_r),
               "ideas_inbox": ideas, "flags": flags, "paused": paused}

    fm = _fm({"type": "memory", "updated": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
              "days_live": days_live, "return": round(ret, 4),
              "hold_return": round(hold_ret, 4) if hold_ret is not None else "n/a", "max_drawdown": round(dd, 4),
              "fills": int(len(trades)), "rides_closed": len(rides), "wins": len(wins), "whipsaws": len(whips),
              "paused": paused, "tags": ["memory"]})
    lines = [fm, "# Trade memory", "",
             "> Written by the bot every hour. Don't edit this note; your changes would be overwritten. "
             "Put thoughts in [[Ideas inbox]] instead.", "",
             "## Scoreboard",
             f"- [[Paper trading|Paper account]]: {_money(value)} from {_money(start_capital)} ({_pct(ret)}) over {days_live} days",
             f"- Holding 50/50 BTC+ETH over the same time: {_pct(hold_ret) if hold_ret is not None else 'n/a'}",
             f"- Worst [[Drawdown|drop]] so far: {dd:.1%} (backtest worst {EXPECT['max_dd']:.0%}, stress tests {EXPECT['worst_stress_dd']:.0%})",
             f"- Fills: {len(trades)} · [[Trading costs|fees and slippage]] paid: {_money(costs)}",
             f"- Completed rides: {len(rides)} · winners: {len(wins)} · [[Whipsaw|whipsaws]] (loss in under {WHIPSAW_DAYS} days): {len(whips)}",
             f"- Open positions: {', '.join(sorted(open_r)) or 'none (all cash)'}", "",
             "## Flags for the next review"]
    lines += [f"- {f}" for f in flags] or ["- Nothing unusual. The bot is behaving like its backtest."]
    lines += ["", "## Completed rides (newest first)"]
    if rides:
        lines += ["| Coin | Opened | Closed | Days | Put in | Got back | Result |", "|---|---|---|---|---|---|---|"]
        for r in reversed(rides[-30:]):
            lines.append(f"| {r['coin']} | {r['start']:%Y-%m-%d} | {r['end']:%Y-%m-%d} | {r['days']:.0f} | "
                         f"{_money(r['spent'])} | {_money(r['got'])} | {_money(r['pnl'])} ({_pct(r['ret'])}) |")
    else:
        lines.append("None yet. A ride is complete when the bot goes from cash into a coin and fully back out.")
    lines += ["", "## Lessons so far",
              _lessons(rides, wins, whips, ret, hold_ret, days_live), "",
              "See also: [[Twin Trend]] · [[Market now]] · [[Lessons learned]] · [[How the bot learns]] · [[Home]]", ""]
    (vault / "Memory" / "Trade memory.md").write_text("\n".join(lines))
    _mark_closed_trades(vault, rides)
    return summary


def _lessons(rides, wins, whips, ret, hold_ret, days):
    """Plain-language takeaways that only use facts the bot has actually seen."""
    if days < 30 or not rides:
        return ("Too early to learn anything. Trend strategies need months and several completed rides "
                "before the numbers mean much; the backtest made about a dozen trades a year.")
    out = [f"- {len(wins)} of {len(rides)} completed rides made money. Trend-following usually wins "
           "less than half the time and earns its keep on a few long rides."]
    if wins:
        best = max(rides, key=lambda r: r["pnl"])
        out.append(f"- Best ride: {best['coin']} for {best['days']:.0f} days, {_money(best['pnl'])}.")
    if whips:
        out.append(f"- {len(whips)} whipsaw(s): in and out at a loss within {WHIPSAW_DAYS} days. That's the cost of the trend filter.")
    if hold_ret is not None:
        out.append(f"- Versus just holding: bot {_pct(ret)}, holding {_pct(hold_ret)}. "
                   + ("Lagging in a rising market is expected; the payoff is smaller crashes."
                      if ret < hold_ret else "Ahead of holding so far."))
    return "\n".join(out)


def _mark_closed_trades(vault, rides):
    """Fill in outcome on trade notes once the ride they belong to is closed."""
    tdir = vault / "Trades"
    if not tdir.exists():
        return
    for r in rides:
        lo, hi = r["start"].strftime("%Y-%m-%d"), r["end"].strftime("%Y-%m-%d")
        res = f"{'win' if r['pnl'] > 0 else 'loss'} {_pct(r['ret'])}"
        for p in tdir.glob(f"* {r['coin']} *.md"):
            day = p.name[:10]
            if lo <= day <= hi:
                t = p.read_text()
                new = re.sub(r'^outcome: ".*"$', f'outcome: "{res}"', t, count=1, flags=re.M)
                if new != t:
                    p.write_text(new)
