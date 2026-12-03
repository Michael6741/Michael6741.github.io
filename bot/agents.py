"""The agents: all 20 methods from the strategy shootout, each running its own paper account.

Every hourly run, each agent:
  - recomputes its signal from the full daily history (data/history/), using the settings the
    shootout picked on 2011-2018 data only
  - on a new daily close, "trades" its own $10,000 paper account to its target, with the same fees
    and slippage as the bot (a 2% minimum move stops tiny daily trades)
  - re-prices its account at live prices

Its memory is written to the Obsidian vault (vault/Agents/<name> agent.md) once per close, and the
website reads data/agents.json. Agents are a live experiment and a source of ideas. They never touch
the real bot, which only trades Twin Trend (see vault/Rules/How the bot learns.md).
"""
import json
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import pandas as pd
import requests

import engine as E

START_CAPITAL = 10_000
MIN_MOVE = 0.02
COST = E.FEE + E.SLIP_MAJOR


# ---------- the 20 methods (same rules as the shootout, settings it picked) ----------
def _w(close, btc, eth=None):
    w = pd.DataFrame(0.0, index=close.index, columns=["BTC", "ETH"])
    w["BTC"] = pd.Series(btc, index=close.index).astype(float).fillna(0).clip(0, 1)
    if eth is not None:
        w["ETH"] = pd.Series(eth, index=close.index).astype(float).fillna(0).clip(0, 1)
    return w


def hold_until(entry, exit_):
    st, out = 0, np.zeros(len(entry))
    e, x = entry.fillna(False).values, exit_.fillna(False).values
    for i in range(len(e)):
        if st == 0 and e[i]:
            st = 1
        elif st == 1 and x[i]:
            st = 0
        out[i] = st
    return pd.Series(out, index=entry.index)


def rsi(px, n):
    d = px.diff(); up = d.clip(lower=0).ewm(alpha=1 / n).mean(); dn = (-d.clip(upper=0)).ewm(alpha=1 / n).mean()
    return 100 - 100 / (1 + up / dn)


P = lambda c: c["BTC"]


def sma_filter(c, o, n): p = P(c); return _w(c, p > p.rolling(n).mean())
def ma_cross(c, o, fast, slow): p = P(c); return _w(c, p.rolling(fast).mean() > p.rolling(slow).mean())
def donchian(c, o, entry, exit): p = P(c); return _w(c, hold_until(p >= p.rolling(entry).max(), p <= p.rolling(exit).min()))
def ts_momentum(c, o, lookback): p = P(c); return _w(c, p / p.shift(lookback) - 1 > 0)
def trend_vote(c, o, lengths): p = P(c); return _w(c, sum((p > p.rolling(n).mean()).astype(float) for n in lengths) / len(lengths))


def macd(c, o, fast, slow, signal):
    p = P(c); m = p.ewm(span=fast).mean() - p.ewm(span=slow).mean()
    return _w(c, m > m.ewm(span=signal).mean())


def kama(c, o, er_n, slow, fast=2):
    p = P(c).values; n = len(p); k = np.full(n, np.nan)
    fs, ss = 2 / (fast + 1), 2 / (slow + 1)
    for i in range(er_n, n):
        ch = abs(p[i] - p[i - er_n]); vol = np.sum(np.abs(np.diff(p[i - er_n:i + 1])))
        er = ch / vol if vol > 0 else 0; sc = (er * (fs - ss) + ss) ** 2
        k[i] = p[i] if np.isnan(k[i - 1]) else k[i - 1] + sc * (p[i] - k[i - 1])
    return _w(c, pd.Series(p > k, index=c.index))


def rsi_dip(c, o, n, buy, sell=70, trend=200):
    p = P(c); r = rsi(p, n); up = p > p.rolling(trend).mean()
    return _w(c, hold_until((r < buy) & up, (r > sell) | ~up))


def bollinger(c, o, n, k):
    p = P(c); m = p.rolling(n).mean(); s = p.rolling(n).std()
    return _w(c, hold_until(p < m - k * s, p > m))


def deep_dip(c, o, dd, hold):
    p = P(c); draw = p / p.rolling(365, min_periods=60).max() - 1
    return _w(c, (draw < -dd).astype(float).rolling(hold, min_periods=1).max())


def vol_target(c, o, tv):
    p = P(c); rv = p.pct_change(fill_method=None).ewm(span=30).std() * np.sqrt(365)
    return _w(c, (tv / rv).clip(upper=1))


def low_vol(c, o, mult, n):
    p = P(c); rv = p.pct_change(fill_method=None).rolling(n).std()
    return _w(c, rv < rv.rolling(365, min_periods=180).median() * mult)


def no_sunday(c, o):
    nxt = (c.index + pd.Timedelta(days=1)).dayofweek          # decided at today's close, held tomorrow
    return _w(c, pd.Series(nxt != 6, index=c.index))


HALVINGS = pd.to_datetime(["2012-11-28", "2016-07-09", "2020-05-11", "2024-04-20", "2028-04-15"])


def halving(c, o, before, after):
    on = pd.Series(False, index=c.index)
    for h in HALVINGS:
        on |= (c.index >= h - pd.Timedelta(days=before)) & (c.index <= h + pd.Timedelta(days=after))
    return _w(c, on)


def turn_of_month(c, o, k):
    nxt = c.index + pd.Timedelta(days=1)
    return _w(c, pd.Series((nxt.day <= k) | (nxt.day > nxt.days_in_month - k), index=c.index))


def _need(o, col):
    if o is None or col not in o or o[col].dropna().empty:
        return None
    return o[col]


def mvrv(c, o, hi, lo):
    m = _need(o, "CapMVRVCur")
    return None if m is None else _w(c, hold_until(m < lo, m > hi).reindex(c.index).ffill(limit=3))


def addresses(c, o, fast, slow):
    a = _need(o, "AdrActCnt")
    return None if a is None else _w(c, (a.rolling(fast).mean() > a.rolling(slow).mean()).reindex(c.index).ffill(limit=3))


def hash_ribbon(c, o, fast, slow):
    h = _need(o, "HashRate")
    return None if h is None else _w(c, (h.rolling(fast).mean() > h.rolling(slow).mean()).reindex(c.index).ffill(limit=3))


def exchange_flow(c, o, n):
    i, x = _need(o, "FlowInExUSD"), _need(o, "FlowOutExUSD")
    return None if i is None or x is None else _w(c, ((x - i).rolling(n).sum() > 0).reindex(c.index).ffill(limit=3))


def eth_btc(c, o, lookback):
    mb = c["BTC"] / c["BTC"].shift(lookback); me = c["ETH"] / c["ETH"].shift(lookback)
    eth = (me > mb) & me.notna()
    return _w(c, ~eth, eth)


# name (matches vault/Strategies/Shootout/<name>.md): function, settings, family, one-line rule
AGENTS = {
    "Moving-average filter": (sma_filter, dict(n=20), "Trend", "Holds BTC while it is above its 20-day average."),
    "Moving-average crossover": (ma_cross, dict(fast=10, slow=50), "Trend", "Holds BTC while its 10-day average is above its 50-day average."),
    "Donchian breakout": (donchian, dict(entry=20, exit=10), "Trend", "Buys BTC on a 20-day high, sells on a 10-day low."),
    "Time-series momentum": (ts_momentum, dict(lookback=14), "Trend", "Holds BTC while it is up over the last 14 days."),
    "Multi-length trend vote": (trend_vote, dict(lengths=(10, 20, 50)), "Trend", "Holds a third of the account in BTC for each of its 10, 20 and 50-day averages it is above."),
    "MACD": (macd, dict(fast=12, slow=26, signal=9), "Trend", "Holds BTC while the MACD line (12/26) is above its 9-day signal line."),
    "Adaptive moving average (KAMA)": (kama, dict(er_n=20, slow=30), "Trend", "Holds BTC while it is above an average that speeds up in trends and slows in chop."),
    "RSI dip-buying in uptrends": (rsi_dip, dict(n=14, buy=40), "Mean reversion", "Buys BTC when 14-day RSI drops below 40 while above its 200-day average; sells when RSI tops 70."),
    "Bollinger band reversion": (bollinger, dict(n=20, k=2.5), "Mean reversion", "Buys BTC 2.5 standard deviations below its 20-day average, sells back at the average."),
    "Buy after deep crashes": (deep_dip, dict(dd=0.3, hold=365), "Mean reversion", "Buys BTC after a 30% fall from its 1-year high and holds for a year."),
    "Volatility targeting": (vol_target, dict(tv=0.3), "Volatility", "Always in BTC, sized to about 30% yearly volatility."),
    "Low-volatility regime": (low_vol, dict(mult=1.2, n=30), "Volatility", "Holds BTC only when 30-day volatility is below 1.2x its 1-year median."),
    "Day-of-week": (no_sunday, dict(), "Calendar", "Holds BTC every day except Sunday."),
    "Halving cycle": (halving, dict(before=365, after=365), "Calendar", "Holds BTC from a year before to a year after each halving."),
    "Turn of the month": (turn_of_month, dict(k=10), "Calendar", "Holds BTC in the first and last 10 days of each month."),
    "MVRV valuation bands": (mvrv, dict(hi=3.5, lo=1.0), "On-chain", "Buys BTC when market value falls below its realized value (MVRV under 1), sells above 3.5."),
    "Active-address momentum": (addresses, dict(fast=30, slow=90), "On-chain", "Holds BTC while 30-day active addresses are above their 90-day average."),
    "Hash-rate ribbon": (hash_ribbon, dict(fast=14, slow=60), "On-chain", "Holds BTC while 14-day hash rate is above its 60-day average."),
    "Exchange net flows": (exchange_flow, dict(n=90), "On-chain", "Holds BTC while more money left exchanges than arrived over 90 days."),
    "ETH-BTC rotation": (eth_btc, dict(lookback=30), "Cross-asset", "Holds whichever of BTC or ETH rose more over the last 30 days."),
}


def onchain():
    """BTC on-chain metrics from Coin Metrics' free community API. Returns None when unreachable or stale."""
    out = {}
    start = (pd.Timestamp.now(tz="UTC") - pd.Timedelta(days=500)).strftime("%Y-%m-%d")
    for m in ("CapMVRVCur", "AdrActCnt", "HashRate", "FlowInExUSD", "FlowOutExUSD"):
        try:
            r = requests.get("https://community-api.coinmetrics.io/v4/timeseries/asset-metrics", timeout=10,
                             params={"assets": "btc", "metrics": m, "frequency": "1d", "start_time": start, "page_size": 10000})
            r.raise_for_status()
            rows = r.json().get("data", [])
            s = pd.Series({pd.Timestamp(x["time"]).tz_localize(None).normalize(): float(x[m]) for x in rows if x.get(m)})
            if len(s) and (pd.Timestamp.now() - s.index.max()).days <= 7:
                out[m] = s.sort_index()
        except Exception:
            pass
    return pd.DataFrame(out) if out else None


# ---------- running ----------
def backtest(w, close):
    """Daily returns after costs (same as the shootout harness, 0.15% a side)."""
    rets = close.pct_change(fill_method=None).fillna(0.0)
    held = w.shift(1).fillna(0.0)
    gross = (held * rets).sum(axis=1)
    drift = (held * (1 + rets)).div((1 + gross).replace(0, np.nan), axis=0).fillna(0)
    return gross - (w - drift).abs().sum(axis=1) * COST


def votes(w, close, since):
    """Each 'vote' is one stretch the agent held a position (cash -> coin -> cash, or a switch between
    coins), measured after costs. Returns counts, win rate and the last few votes, for votes started on
    or after `since`."""
    r = backtest(w, close)
    held = w.gt(1e-9)
    state = held["BTC"].astype(int) + 2 * held["ETH"].astype(int)       # 0 cash, 1 BTC, 2 ETH, 3 both
    out, start, cur = [], None, 0
    idx = list(w.index)
    for i, d in enumerate(idx):
        st = int(state.iloc[i])
        if st != cur:
            if cur != 0 and start is not None:
                out.append((idx[start], d, float((1 + r.iloc[start:i + 1]).prod() - 1), True))
            start = i if st != 0 else None
            cur = st
    if cur != 0 and start is not None:
        out.append((idx[start], None, float((1 + r.iloc[start:]).prod() - 1), False))
    openv = out[-1] if out and not out[-1][3] else None
    done = [v for v in out if v[3] and v[0] >= pd.Timestamp(since)]
    wins = [v for v in done if v[2] > 0]
    return {"votes": len(done), "wins": len(wins), "win_rate": len(wins) / len(done) if done else None,
            "avg_win": float(np.mean([v[2] for v in wins])) if wins else None,
            "avg_loss": float(np.mean([v[2] for v in done if v[2] <= 0])) if len(wins) < len(done) else None,
            "open": {"since": openv[0].strftime("%Y-%m-%d"), "ret": openv[2]} if openv else None,
            "recent": [{"in": a.strftime("%Y-%m-%d"), "out": b.strftime("%Y-%m-%d"), "ret": round(x, 4)}
                       for a, b, x, _ in done[-6:]]}


def _stats(r, w=None):
    eq = (1 + r).cumprod()
    return {"return": float(eq.iloc[-1] - 1), "max_dd": float((eq / eq.cummax() - 1).min()),
            "time_in": float((w.sum(axis=1) > 1e-9).mean()) if w is not None else float((r != 0).mean())}


def curve(r):
    """Weekly growth of $1 over the window, for sparklines."""
    eq = (1 + r).cumprod()
    return [round(float(v), 4) for v in eq.iloc[::7].tolist() + [eq.iloc[-1]]]


def last_year(w, close):
    r = backtest(w, close).iloc[-365:]
    return _stats(r, w.iloc[-365:]), curve(r)


def run(root, hist, px, close_day, research):
    """Update every agent. Returns the dict written to data/agents.json."""
    root = Path(root)
    sp = root / "paper" / "agents.json"
    state = json.loads(sp.read_text()) if sp.exists() else {}
    close = pd.DataFrame({c: hist[c] for c in ("BTC", "ETH")})
    close = close[close.index <= pd.Timestamp(close_day)]
    oc = onchain()
    now = datetime.now(timezone.utc).isoformat(timespec="seconds")
    out, trades_log = {}, []
    for name, (fn, kw, fam, rule) in AGENTS.items():
        st = state.setdefault(name, {"cash": START_CAPITAL, "units": {"BTC": 0.0, "ETH": 0.0}, "started": now,
                                     "last_decision_close": None, "flips": []})
        w = fn(close, oc, **kw)
        online = w is not None
        if not online:
            w = _w(close, 0.0)
        w = w.reindex(close.index).fillna(0.0)
        target = w.iloc[-1]
        value = st["cash"] + sum(st["units"][c] * px[c] for c in ("BTC", "ETH"))
        cur = {c: st["units"][c] * px[c] / value if value else 0 for c in ("BTC", "ETH")}
        traded = []
        if st["last_decision_close"] != close_day:
            gap = sum(abs(target[c] - cur[c]) for c in ("BTC", "ETH"))
            if gap > MIN_MOVE or (target.sum() < 1e-9 and sum(cur.values()) > 1e-9):
                for c in ("BTC", "ETH"):
                    usd = (target[c] - cur[c]) * value
                    if abs(usd) < 1:
                        continue
                    fill = px[c] * (1 + COST) if usd > 0 else px[c] * (1 - COST)
                    qty = usd / px[c]
                    st["units"][c] += qty; st["cash"] -= qty * fill
                    t = {"time": now, "agent": name, "coin": c, "side": "BUY" if qty > 0 else "SELL",
                         "qty": abs(qty), "price": px[c], "fill_price": fill, "usd": abs(qty * fill)}
                    traded.append(t); trades_log.append(t)
            val_now = st["cash"] + sum(st["units"][c] * px[c] for c in ("BTC", "ETH"))
            hold_now = "+".join(c for c in ("BTC", "ETH") if target[c] > 1e-9) or "cash"
            if st.get("trip_open") and st["trip_open"]["holding"] != hold_now:
                t0 = st.pop("trip_open")
                st.setdefault("trips", []).append({"in": t0["close"], "out": close_day, "holding": t0["holding"],
                                                   "ret": round(val_now / t0["value"] - 1, 5)})
            if hold_now != "cash" and not st.get("trip_open"):
                st["trip_open"] = {"close": close_day, "holding": hold_now, "value": val_now}
            prev = st.get("signal")
            sig = "offline" if not online else ("in" if target.sum() > 1e-9 else "out")
            if prev != sig:
                st["flips"] = (st["flips"] + [{"close": close_day, "from": prev, "to": sig,
                                               "btc": round(float(close["BTC"].iloc[-1]), 2)}])[-30:]
            st["signal"] = sig
            st["last_decision_close"] = close_day
            st.setdefault("daily", []).append([close_day, round(st["cash"] + sum(st["units"][c] * px[c] for c in ("BTC", "ETH")), 2)])
            st["daily"] = st["daily"][-400:]
        value = st["cash"] + sum(st["units"][c] * px[c] for c in ("BTC", "ETH"))
        last365, crv = last_year(w, close)
        yr_ago = (close.index[-1] - pd.Timedelta(days=365)).strftime("%Y-%m-%d")
        v365, v19 = votes(w, close, yr_ago), votes(w, close, "2019-01-01")
        live = st.get("trips", [])
        res = research.get(name, {})
        out[name] = {"family": fam, "rule": rule, "settings": kw, "online": online, "signal": st["signal"],
                     "target": {c: round(float(target[c]), 4) for c in ("BTC", "ETH")},
                     "value": round(value, 2), "return": value / START_CAPITAL - 1, "started": st["started"],
                     "flips": st["flips"][-5:],
                     "last365": last365, "curve": crv, "research": res, "traded_now": bool(traded),
                     "votes_365": v365, "votes_2019": v19,
                     "votes_live": {"votes": len(live), "wins": sum(1 for t in live if t["ret"] > 0),
                                    "open": st.get("trip_open")}}
    sp.parent.mkdir(parents=True, exist_ok=True)
    sp.write_text(json.dumps(state, indent=1, default=float))
    if trades_log:
        tf = root / "paper" / "agent_trades.csv"
        pd.DataFrame(trades_log).to_csv(tf, mode="a", header=not tf.exists(), index=False)
    return {"updated_utc": now, "close": close_day, "onchain_online": oc is not None, "agents": out}


# ---------- vault ----------
def _p(x, signed=True):
    return "n/a" if x is None else (f"{x:+.1%}" if signed else f"{x:.0%}")


def _votes(v):
    if not v["votes"]:
        return "no completed votes" + (f" (holding since {v['open']['since']}, {_p(v['open']['ret'])})" if v.get("open") else "")
    s = f"**{v['wins']} of {v['votes']}** made money ({v['win_rate']:.0%})"
    if v.get("avg_win") is not None:
        s += f", average win {_p(v['avg_win'])}"
    if v.get("avg_loss") is not None:
        s += f", average loss {_p(v['avg_loss'])}"
    return s


def write_vault(vault, data, bot):
    """One memory note per agent + a leaderboard. Called once per daily close."""
    d = Path(vault) / "Agents"
    d.mkdir(parents=True, exist_ok=True)
    ag = data["agents"]
    for name, a in ag.items():
        res = a["research"]
        flips = "\n".join(f"| {f['close']} | {f['from'] or 'start'} → {f['to']} | ${f['btc']:,.0f} |" for f in reversed(a["flips"])) \
            or "| | No signal changes yet | |"
        sig = {"in": "invested", "out": "in cash", "offline": "offline (no live data)"}[a["signal"]]
        tgt = ", ".join(f"{c} {v:.0%}" for c, v in a["target"].items() if v > 0) or "all cash"
        tags = ["agent", a["family"].lower().replace(" ", "-"), a["signal"]]
        offline = ("\n> This agent needs on-chain data. The free Coin Metrics feed it was tested on stopped updating, so it "
                   "sits in cash until a live source works. See [[On-chain data]] and [[Paid on-chain data for MVRV]].\n"
                   if not a["online"] else "")
        (d / f"{name} agent.md").write_text(f"""---
type: agent
family: "{a['family']}"
signal: "{a['signal']}"
paper_value: {a['value']}
paper_return: {a['return']:.4f}
last_365d_return: {a['last365']['return']:.4f}
tests_passed: {res.get('passes', 'n/a')}
updated: "{data['updated_utc'][:16].replace('T', ' ')} UTC"
tags: [{', '.join(tags)}]
---
# {name} agent

> Written by the bot once per daily close. Paper money only; this agent never trades for the real bot.
{offline}
**Rule:** {a['rule']} Strategy note: [[{name}]]

## Right now ({data['close']} close)
- Signal: **{sig}** ({tgt})
- Paper account: ${a['value']:,.2f} from ${START_CAPITAL:,} ({_p(a['return'])}) since {a['started'][:10]}
- Same rules over the last 365 days, after costs: {_p(a['last365']['return'])}, worst drop {_p(a['last365']['max_dd'])}, invested {_p(a['last365']['time_in'], False)} of days

## Votes that made money
Each vote is one stretch holding a position, from buying to selling, after costs.
- Last 365 days: {_votes(a['votes_365'])}
- Since 2019: {_votes(a['votes_2019'])}
- Live paper: {a['votes_live']['wins']} of {a['votes_live']['votes']} closed votes made money{' (one open since ' + a['votes_live']['open']['close'] + ')' if a['votes_live'].get('open') else ''}

## From the research ([[Strategy shootout (Dec 2026)]])
- Passed {res.get('passes', '?')} of 6 tests · 2019-2026: {_p(res.get('oos_CAGR'))}/yr, Sharpe {res.get('oos_Sharpe', 0):.2f}, worst drop {_p(res.get('oos_MaxDD'))}

## Signal changes (memory)
| Close | Change | BTC price |
|---|---|---|
{flips}

Family: [[{ {'Trend': 'Trend following', 'Mean reversion': 'Mean reversion', 'Volatility': 'Volatility', 'Calendar': 'Seasonality', 'On-chain': 'On-chain data', 'Cross-asset': 'ETH-BTC ratio'}[a['family']] }]] · Compare: [[Twin Trend]] · All agents: [[Agent leaderboard]] · Today: [[{data['close']}]]
""")
    rows = sorted(ag.items(), key=lambda kv: -kv[1]["last365"]["return"])
    lines = "\n".join(f"| [[{n} agent\\|{n}]] | {a['family']} | {a['signal']} | {a['votes_365']['wins']}/{a['votes_365']['votes']} | {_p(a['return'])} | {_p(a['last365']['return'])} | "
                      f"{_p(a['last365']['max_dd'])} | {a['research'].get('passes', '?')}/6 |" for n, a in rows)
    (d / "Agent leaderboard.md").write_text(f"""---
type: index
updated: "{data['updated_utc'][:16].replace('T', ' ')} UTC"
tags: [agent, hub]
---
# Agent leaderboard

All 20 methods from the [[Strategy shootout (Dec 2026)]] trade their own $10,000 paper account every day. They're a live experiment: the real bot only follows [[Twin Trend]], and an agent only gets near it through a tested review ([[How the bot learns]]).

**[[Twin Trend]] (the bot):** paper account ${bot['value']:,.2f} ({_p(bot['return'])}).

| Agent | Family | Signal | Winning votes (365d) | Paper since start | Last 365 days (sim.) | Worst drop (365d) | Tests passed |
|---|---|---|---|---|---|---|---|
{lines}

"Last 365 days" replays each agent's exact rules over the past year with costs, so it means something from day one; "paper since start" is the live record. A year is short: don't crown a winner from this table alone ([[Lesson - Few independent cases]], [[Overfitting]]).

Website: https://michael6741.github.io/agents.html
""")
