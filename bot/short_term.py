"""Short-term trading test (Dec 2026): can small, fast moves be traded for a daily profit?

Classic short-horizon rules on 4-hour BTC and ETH bars (Coinbase, from 2017), each scored from 2019 on
at three cost levels per side: none, 0.05% (best-case maker fees) and 0.15% (the bot's normal cost).
Also reports the average gross gain per trade (before costs), which has to beat the round-trip cost to
make money at all. The time-of-day rule picks its best 4-hour slot on 2017-18 only, then is tested on
2019 onward, to show what picking a pattern after the fact does.

Run:  python3 bot/short_term.py   -> results/short_term.json
"""
import json
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
BARS_YEAR = 365 * 6
START = "2019-01-01"
COSTS = (0.0, 0.0005, 0.0015)


def bars(coin):
    df = pd.read_csv(ROOT / "data" / "extra" / f"{coin}_4h.csv", parse_dates=["time"], index_col="time")
    df = df[~df.index.duplicated(keep="last")].sort_index()
    return df.asfreq("4h").ffill(limit=2)


def hold_for(entry, n):
    """In the market for the n bars after each entry signal (a new signal extends the hold)."""
    return entry.astype(float).rolling(n, min_periods=1).max().fillna(0)


def rsi(p, n=14):
    d = p.diff()
    up, dn = d.clip(lower=0).ewm(alpha=1 / n).mean(), (-d.clip(upper=0)).ewm(alpha=1 / n).mean()
    return 100 - 100 / (1 + up / dn)


def hold_until(entry, exit_):
    st, out = 0.0, np.zeros(len(entry))
    for i, (e, x) in enumerate(zip(entry.fillna(False).values, exit_.fillna(False).values)):
        st = 1.0 if e else (0.0 if x else st)
        out[i] = st
    return pd.Series(out, index=entry.index)


def rules(df):
    p = df["close"]
    r = p.pct_change(fill_method=None)
    day = p.resample("D").last()
    dr = day.pct_change(fill_method=None)
    # a day's signal is known at its close, i.e. at the end of its last (20:00) bar, and is held from the next bar
    to_bars = lambda s: s.set_axis(s.index + pd.Timedelta(hours=20)).reindex(p.index, method="ffill").fillna(0)
    out = {}
    for x in (0.02, 0.03, 0.05):
        out[f"Buy after a {x:.0%} 4-hour drop, hold 1 day"] = hold_for(r <= -x, 6)
    out["Hold the next 4 hours if the last 4 hours rose"] = (r > 0).astype(float)
    out["Hold tomorrow if today rose (daily momentum)"] = to_bars((dr > 0).astype(float))
    out["Hold tomorrow if today fell (daily reversal)"] = to_bars((dr < 0).astype(float))
    out["1-day vs 4-day average crossover on 4-hour bars"] = (p.rolling(6).mean() > p.rolling(24).mean()).astype(float)
    out["RSI(14) on 4-hour bars: buy under 30, sell over 50"] = hold_until(rsi(p) < 30, rsi(p) > 50)
    out["Break above the last day's high, hold 1 day"] = hold_for(p > df["high"].rolling(6).max().shift(1), 6)
    # time of day: best 4-hour slot picked on 2017-18 only
    slot = pd.Series(p.index.hour, index=p.index)
    nxt = r.shift(-1)
    train = nxt[:"2018-12-31"].groupby(slot[:"2018-12-31"]).mean()
    best = int(train.idxmax())
    h0 = (best + 4) % 24                      # weight set at slot `best` is held over the next bar
    out[f"Best time of day (held {h0:02d}:00-{(h0 + 4) % 24:02d}:00 UTC, picked on 2017-18)"] = (slot == best).astype(float)
    return out, best


def score(w, p, cost):
    r = p.pct_change(fill_method=None).fillna(0)
    held = w.shift(1).fillna(0)
    turn = w.diff().abs().fillna(0)
    net = (held * r - turn * cost)[START:]
    eq = (1 + net).cumprod()
    yrs = len(net) / BARS_YEAR
    daily = (1 + net).resample("D").prod() - 1
    active = daily[held[START:].resample("D").max() > 0]
    return {"cagr": float(eq.iloc[-1] ** (1 / yrs) - 1),
            "sharpe": float(net.mean() / net.std() * np.sqrt(BARS_YEAR)) if net.std() > 0 else 0.0,
            "max_dd": float((eq / eq.cummax() - 1).min()),
            "days_up_when_trading": float((active > 0).mean()) if len(active) else 0.0}


def trades(w):
    """Round trips per year and the average gross gain per round trip (before costs)."""
    w = w[START:]
    entries = int(((w > 0) & (w.shift(1).fillna(0) == 0)).sum())
    return entries / (len(w) / BARS_YEAR), entries


def main():
    res = {"start": START, "costs": COSTS, "coins": {}}
    for coin in ("BTC", "ETH"):
        df = bars(coin)
        p = df["close"]
        rs, best = rules(df)
        r = p.pct_change(fill_method=None).fillna(0)
        hold = {c: score(pd.Series(1.0, index=p.index), p, 0.0) for c in [0]}[0]
        res["coins"][coin] = {"hold": hold, "data": [str(p.index[0]), str(p.index[-1])], "rules": {}}
        print(f"\n{coin}  hold: {hold['cagr']:+.0%}/yr Sharpe {hold['sharpe']:.2f} dd {hold['max_dd']:.0%}")
        for name, w in rs.items():
            per_year, n = trades(w)
            gross = float((w.shift(1).fillna(0) * r)[START:].sum() / max(n, 1))
            s = {f"{c:.2%}": score(w, p, c) for c in COSTS}
            res["coins"][coin]["rules"][name] = {"trades_per_year": per_year, "gross_per_trade": gross, "score": s}
            print(f"  {name[:58]:58s} {per_year:5.0f}/yr gross/trade {gross:+.2%} | "
                  + " | ".join(f"{k}: {v['cagr']:+.0%} Sh {v['sharpe']:.2f}" for k, v in s.items())
                  + f" | days up {s['0.15%']['days_up_when_trading']:.0%}")
    res["updated"] = pd.Timestamp.now(tz="UTC").isoformat(timespec="seconds")
    (ROOT / "results" / "short_term.json").write_text(json.dumps(res, indent=1))
    return res


if __name__ == "__main__":
    main()
