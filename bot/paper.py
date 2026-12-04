"""Paper-trading bot for the Twin Trend strategy. Simulated money only: it never connects
to an exchange account and cannot place real orders.

Run once a day, a few minutes after 00:00 UTC (the daily close), e.g. with cron:
    5 0 * * *  cd /path/to/cryptobot && python3 bot/paper.py >> paper/log.txt 2>&1

Each run: download daily closes -> compute today's target weights -> if the portfolio is more
than 10% away from target, "trade" at the current price minus fees/slippage -> save state.
State lives in paper/state.json, every fill in paper/trades.csv, daily values in paper/equity.csv.
Memory (journal, trade notes, trade-memory summary) is written to the Obsidian vault in vault/ by memory.py.
"""
import argparse, json, sys, time
from datetime import datetime, timezone
from pathlib import Path
import numpy as np, pandas as pd, requests

sys.path.insert(0, str(Path(__file__).parent))
import engine as E, strategies as S, strategy as ST, memory as M, market as MK, agents as AG

UA = {"User-Agent": "Mozilla/5.0"}
COINS = list(ST.PARAMS["syms"])


def fetch_daily(sym, days=500):
    """Daily USD closes. Tries Coinbase's public candles first, falls back to Yahoo Finance."""
    try:
        out = []
        end = int(time.time())
        while len(out) < days:
            start = end - 300 * 86400
            r = requests.get(f"https://api.exchange.coinbase.com/products/{sym}-USD/candles",
                             params={"granularity": 86400, "start": datetime.fromtimestamp(start, timezone.utc).isoformat(),
                                     "end": datetime.fromtimestamp(end, timezone.utc).isoformat()}, headers=UA, timeout=20)
            r.raise_for_status(); rows = r.json()
            if not rows: break
            out += rows; end = start
        s = pd.Series({pd.Timestamp(t, unit="s"): c for t, lo, hi, o, c, v in out}).sort_index()
        return s[~s.index.duplicated()], "coinbase"
    except Exception:
        r = requests.get(f"https://query1.finance.yahoo.com/v8/finance/chart/{sym}-USD", headers=UA, timeout=20,
                         params={"range": "2y", "interval": "1d"})
        r.raise_for_status(); res = r.json()["chart"]["result"][0]
        q = res["indicators"]["quote"][0]
        idx = pd.to_datetime(res["timestamp"], unit="s").normalize()
        # Yahoo sometimes leaves a finished day's close empty; for 24/7 crypto the next day's open is that close.
        s = pd.Series(q["close"], index=idx, dtype=float).fillna(pd.Series(q["open"], index=idx, dtype=float).shift(-1))
        return s.dropna().groupby(level=0).last(), "yahoo"


def live_price(sym, fallback):
    try:
        r = requests.get(f"https://api.exchange.coinbase.com/products/{sym}-USD/ticker", headers=UA, timeout=10)
        r.raise_for_status(); return float(r.json()["price"])
    except Exception:
        pass
    try:
        r = requests.get(f"https://query1.finance.yahoo.com/v8/finance/chart/{sym}-USD", headers=UA, timeout=10,
                         params={"range": "1d", "interval": "5m"})
        r.raise_for_status(); return float(r.json()["chart"]["result"][0]["meta"]["regularMarketPrice"])
    except Exception:
        return float(fallback)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", default=str(E.ROOT / "paper"), help="where state/trades/equity are kept")
    ap.add_argument("--capital", type=float, default=10_000, help="starting paper USD (first run only)")
    ap.add_argument("--dry", action="store_true", help="show the decision without saving anything")
    ap.add_argument("--snapshot", help="also write a dashboard snapshot JSON to this path")
    ap.add_argument("--vault", default=str(E.ROOT / "vault"), help="Obsidian vault the bot keeps its memory in")
    a = ap.parse_args()
    d = Path(a.dir); d.mkdir(parents=True, exist_ok=True)
    sp = d / "state.json"
    state = json.loads(sp.read_text()) if sp.exists() else {"cash": a.capital, "units": {c: 0.0 for c in COINS},
                                                           "started": datetime.now(timezone.utc).isoformat()}

    today = pd.Timestamp.now(tz="UTC").tz_localize(None).normalize()
    closes, src = {}, {}
    for c in COINS:
        closes[c], src[c] = fetch_daily(c)
    close = pd.DataFrame(closes)
    close = close[close.index < today].asfreq("D").ffill(limit=2)        # completed days only
    params = dict(ST.PARAMS); band = params.pop("band")
    target = S.ensemble(close, None, **params).iloc[-1][COINS].fillna(0)

    px = {c: live_price(c, close[c].iloc[-1]) for c in COINS}
    value = state["cash"] + sum(state["units"][c] * px[c] for c in COINS)
    cur = pd.Series({c: state["units"][c] * px[c] / value for c in COINS})
    gap = float((target - cur).abs().sum())
    going_flat = target.sum() < 1e-9 and cur.sum() > 1e-9
    close_day = str(close.index[-1].date())
    # Safe to run as often as you like: it trades at most once per daily close,
    # and other runs only re-price the account.
    already = state.get("last_decision_close") == close_day
    controls = M.read_controls(a.vault)          # pause switch in vault/Rules/Controls.md
    trades = []
    if not already and not controls["paused"] and (gap > band or going_flat):
        for c in COINS:
            usd = (target[c] - cur[c]) * value
            if abs(usd) < 1:
                continue
            cost = E.FEE + (E.SLIP_MAJOR if c in E.MAJORS else E.SLIP_ALT)
            fill = px[c] * (1 + cost) if usd > 0 else px[c] * (1 - cost)
            qty = usd / px[c]
            state["units"][c] += qty
            state["cash"] -= qty * fill
            trades.append({"time": datetime.now(timezone.utc).isoformat(timespec="seconds"), "coin": c,
                           "side": "BUY" if qty > 0 else "SELL", "qty": abs(qty), "price": px[c],
                           "fill_price": fill, "usd": abs(qty * fill)})
    value_after = state["cash"] + sum(state["units"][c] * px[c] for c in COINS)
    state["last_decision_close"] = close_day
    state.setdefault("start_capital", a.capital)

    report = {"time_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"), "data_source": src,
              "last_close_date": str(close.index[-1].date()), "prices": px,
              "target_weights": target.round(4).to_dict(), "weights_before": cur.round(4).to_dict(),
              "gap": round(gap, 4), "decision_already_made_for_this_close": already, "traded": bool(trades), "portfolio_usd": round(value_after, 2),
              "cash_usd": round(state["cash"], 2), "paused": controls["paused"]}
    print(json.dumps(report, indent=1))
    if a.dry:
        print("(dry run: nothing saved)"); return
    sp.write_text(json.dumps(state, indent=1))
    if trades:
        tf = d / "trades.csv"
        pd.DataFrame(trades).to_csv(tf, mode="a", header=not tf.exists(), index=False)
    ef = d / "equity.csv"
    pd.DataFrame([{"time": report["time_utc"], "portfolio_usd": value_after, "cash_usd": state["cash"],
                   **{f"{c}_units": state["units"][c] for c in COINS}, **{f"{c}_price": px[c] for c in COINS}}]
                 ).to_csv(ef, mode="a", header=not ef.exists(), index=False)
    # memory: journal + trade notes once per close, then re-read every past trade into a summary
    sig = M.signals(close, target, px, ST.PARAMS)
    market = {}
    try:   # market knowledge is context only: it never touches target or trades above
        hist = MK.append_closes(close)
        if not already:
            MK.build_notes(a.vault, hist)
        market = MK.market_now(a.vault, hist, MK.fear_greed())
    except Exception as e:
        print("market notes skipped:", e)
    try:   # the 20 shootout agents: separate paper accounts, never affect the bot's own trades
        if market:
            research = json.loads((E.ROOT / "results" / "agents_research.json").read_text())
            ag = AG.run(E.ROOT, hist, px, close_day, research)
            ch = pd.DataFrame({c: hist[c] for c in COINS})
            ch = ch[ch.index <= pd.Timestamp(close_day)]
            tw = ST.target_weights(ch)[COINS].fillna(0)
            tw_stats, tw_curve = AG.last_year(tw, ch)
            yr_ago = (ch.index[-1] - pd.Timedelta(days=365)).strftime("%Y-%m-%d")
            hold_w = pd.DataFrame({"BTC": 1.0, "ETH": 0.0}, index=ch.index)
            hd_stats, hd_curve = AG.last_year(hold_w, ch)
            ag["hold_btc"] = {"last365": hd_stats, "curve": hd_curve}
            ag["bot"] = {"value": value_after, "return": value_after / state["start_capital"] - 1,
                         "last365": tw_stats, "curve": tw_curve,
                         "votes_365": AG.votes(tw, ch, yr_ago), "votes_2019": AG.votes(tw, ch, "2019-01-01"),
                         "target": target.round(4).to_dict(), "research": research.get("_twin"), "hodl": research.get("_hodl")}
            (E.ROOT / "data" / "agents.json").write_text(json.dumps(ag, default=float))
            if not already:
                AG.write_vault(a.vault, ag, ag["bot"])
    except Exception as e:
        print("agents skipped:", e)
    M.record_decision(a.vault, close_day, sig, gap, band, trades, value_after, state["cash"], controls["paused"], already,
                      MK.one_liner(market) if market else "", market)
    mem = M.update_memory(a.vault, d, px, value_after, state["start_capital"], state.get("started"), controls["paused"])
    print("memory:", json.dumps({k: mem[k] for k in ("rides_closed", "wins", "whipsaws", "max_dd", "flags")}, default=float))
    if a.snapshot:
        mem = {**mem, "market": {c: {k: v for k, v in (market.get(c) or {}).items() if k != "analogs"}
                                 | {"analog_up30": ((market.get(c) or {}).get("analogs") or {}).get("fwd30_up")}
                                 for c in COINS if market.get(c)}, "fear_greed": market.get("fear_greed")}
        write_snapshot(Path(a.snapshot), d, state, close, target, px, src, value_after, mem)


def write_snapshot(path, d, state, close, target, px, src, value, mem=None):
    """Compact JSON the live dashboard renders (stored in the artifact's database)."""
    n = ST.PARAMS["lengths"][0]
    hist = close.tail(n + 180)
    sma = hist.rolling(n).mean().tail(180)
    hist = hist.tail(180)
    ratio = close["ETH"] / close["BTC"]
    coins = {}
    for c in COINS:
        r = close[c].pct_change(fill_method=None)
        coins[c] = {"price": px[c], "close": float(close[c].iloc[-1]), "sma": float(sma[c].iloc[-1]),
                    "above": bool(close[c].iloc[-1] > sma[c].iloc[-1]),
                    "vol30": float(r.ewm(span=30).std().iloc[-1] * np.sqrt(365)),
                    "chg1d": float(px[c] / close[c].iloc[-1] - 1), "chg30d": float(px[c] / close[c].iloc[-31] - 1),
                    "target": float(target[c]), "units": state["units"][c], "usd": state["units"][c] * px[c]}
    eq = pd.read_csv(d / "equity.csv", parse_dates=["time"]) if (d / "equity.csv").exists() else pd.DataFrame()
    eq_pts = []
    if len(eq):
        eq = eq.set_index("time")["portfolio_usd"]
        eq = pd.concat([eq[eq.index < eq.index[-1] - pd.Timedelta(days=30)].resample("D").last().dropna(),
                        eq[eq.index >= eq.index[-1] - pd.Timedelta(days=30)]])
        eq_pts = [[t.strftime("%Y-%m-%dT%H:%M"), round(float(v), 2)] for t, v in eq.items()]
    trades = pd.read_csv(d / "trades.csv").tail(50).to_dict("records") if (d / "trades.csv").exists() else []
    summ = json.loads((E.ROOT / "results" / "summary.json").read_text()) if (E.ROOT / "results" / "summary.json").exists() else {}
    snap = {"updated_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"), "source": src,
            "last_close_date": str(close.index[-1].date()), "params": {"sma": n, "target_vol": ST.PARAMS["target_vol"], "band": ST.PARAMS["band"]},
            "tilt": "ETH" if ratio.iloc[-1] > ratio.rolling(50).mean().iloc[-1] else "BTC",
            "coins": coins, "account": {"value": value, "cash": state["cash"], "start": state.get("start_capital", 10000),
                                        "started": state.get("started")},
            "history": {"dates": [x.strftime("%Y-%m-%d") for x in hist.index],
                        **{c: [round(float(v), 4) for v in hist[c]] for c in COINS},
                        **{c + "_sma": [round(float(v), 4) for v in sma[c]] for c in COINS}},
            "equity": eq_pts, "trades": trades, "memory": mem or {},
            "backtest": {"stress": summ.get("stress", {}), "walk_forward": summ.get("walk_forward", {}).get("stats_2022_on", {})}}
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(snap, default=float))


if __name__ == "__main__":
    main()
