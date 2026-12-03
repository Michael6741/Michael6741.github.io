"""Final evaluation of the chosen strategy: periods, yearly table, robustness, walk-forward."""
import itertools, json, sys
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).parent))
import engine as E, strategies as S, strategy as ST

close, vol = E.load()
OUT = E.ROOT / "results"
PERIODS = {"Before research window (2015-02 to 2018-02, BTC only)": ("2015-02-01", "2018-02-28"),
           "Research window (2018-03 to 2021-12)": ("2018-03-01", "2021-12-31"),
           "Out-of-sample test (2022-01 to now)": ("2022-01-01", None),
           "Full history (2015-02 to now)": ("2015-02-01", None)}

w_main = ST.target_weights(close, vol)
bh5050 = pd.DataFrame(0.0, index=close.index, columns=close.columns)
bh5050["BTC"] = 1.0
bh5050.loc[close["ETH"].notna(), ["BTC", "ETH"]] = 0.5
bh5050 = bh5050.where(S.rebalance_days(close.index, 30), np.nan).ffill()
strats = {"Twin Trend (bot)": w_main,
          "BTC buy & hold": S.hodl(close),
          "BTC/ETH 50-50 buy & hold": bh5050,
          "BTC 200-day trend (classic rule)": S.sma_trend(close, n=200)}
rets = {k: E.run(w, close) for k, w in strats.items()}

table = []
for pname, (a, b) in PERIODS.items():
    for k, r in rets.items():
        s = E.stats(r[a:b]); table.append({"period": pname, "strategy": k, **s})
table = pd.DataFrame(table)

eq = pd.DataFrame({k: (1 + r["2015-02-01":]).cumprod() for k, r in rets.items()})
yearly = pd.DataFrame({k: (1 + r["2015-02-01":]).groupby(r["2015-02-01":].index.year).prod() - 1 for k, r in rets.items()})
expo = w_main[["BTC", "ETH"]]["2015-02-01":]

# robustness: neighbours of the chosen settings, scored on the out-of-sample test
rob = []
for L, tv, tilt in itertools.product((30, 40, 50, 60, 70, 100, 150), (0.3, 0.4, 0.5, 0.6), (True, False)):
    r = E.run(S.ensemble(close, vol, ("BTC", "ETH"), (L,), tv, rel_tilt=tilt, band=0.1), close)
    s = E.stats(r["2022-01-01":]); rob.append({"sma": L, "target_vol": tv, "tilt": tilt, **s})
rob = pd.DataFrame(rob)

# stress tests
stress = {}
stress["Trades one day late"] = E.stats(E.run(w_main.shift(1), close)["2022-01-01":])
f0, s0 = E.FEE, E.SLIP_MAJOR
E.FEE, E.SLIP_MAJOR = f0 * 2, s0 * 2
stress["Double fees and slippage"] = E.stats(E.run(w_main, close)["2022-01-01":])
E.FEE, E.SLIP_MAJOR = 0.0, 0.0
stress["No costs at all"] = E.stats(E.run(w_main, close)["2022-01-01":])
E.FEE, E.SLIP_MAJOR = f0, s0
stress["As tested"] = E.stats(rets["Twin Trend (bot)"]["2022-01-01":])

# walk-forward: each January pick SMA/vol target with best Sharpe over all prior data, trade that year
wf_parts, wf_picks = [], []
grid = list(itertools.product((30, 40, 50, 60, 70, 100, 150), (0.3, 0.4, 0.5, 0.6)))
cache = {g: E.run(S.ensemble(close, vol, ("BTC", "ETH"), (g[0],), g[1], rel_tilt=True, band=0.1), close) for g in grid}
for yr in range(2018, int(close.index[-1].year) + 1):
    best = max(grid, key=lambda g: E.stats(cache[g]["2015-02-01":f"{yr-1}-12-31"]).get("Sharpe", -9))
    wf_parts.append(cache[best][f"{yr}-01-01":f"{yr}-12-31"]); wf_picks.append({"year": yr, "sma": best[0], "target_vol": best[1]})
wf = pd.concat(wf_parts)
walk = {"picks": wf_picks, "stats_2018_on": E.stats(wf), "stats_2022_on": E.stats(wf["2022-01-01":])}

# trading activity
dw = w_main.diff().abs().sum(axis=1)
activity = {"trades_per_year": float((dw["2018":] > 1e-9).sum() / (len(dw["2018":]) / 365)),
            "avg_invested": float(expo.sum(axis=1).mean()),
            "pct_days_fully_cash": float((expo.sum(axis=1) < 1e-9).mean())}

table.to_csv(OUT / "period_stats.csv", index=False)
eq.to_csv(OUT / "equity_curves.csv"); yearly.to_csv(OUT / "yearly_returns.csv")
expo.to_csv(OUT / "exposure.csv"); rob.to_csv(OUT / "robustness.csv", index=False)
json.dump({"stress": stress, "walk_forward": walk, "activity": activity,
           "params": {k: list(v) if isinstance(v, tuple) else v for k, v in ST.PARAMS.items()},
           "data_end": str(close.index[-1].date())}, open(OUT / "summary.json", "w"), indent=1, default=float)

pd.set_option("display.width", 220)
print(table.pivot_table(index="strategy", columns="period", values=["CAGR", "MaxDD", "Sharpe"]).round(2).to_string())
print(yearly.round(2).to_string())
print(json.dumps({"stress": stress, "walk": walk, "activity": activity}, indent=1, default=lambda x: round(float(x), 3)))
print("robust OOS Sharpe median", rob.Sharpe.median(), "share > BTC hodl Sharpe", (rob.Sharpe > table.query("strategy=='BTC buy & hold' and period.str.startswith('Out')").Sharpe.iloc[0]).mean())
