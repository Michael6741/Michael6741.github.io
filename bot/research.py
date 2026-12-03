"""Grid-search candidate strategies on the TRAIN period only, then report the untouched TEST period."""
import itertools, sys, json
import pandas as pd
sys.path.insert(0, str(__import__("pathlib").Path(__file__).parent))
import engine as E, strategies as S

TRAIN = ("2018-03-01", "2021-12-31")   # alt data starts Nov 2017; 120-day warm-up
TEST = ("2022-01-01", None)
close, vol = E.load()

rows = []
def add(name, family, params, w):
    r = E.run(w, close)
    tr = E.stats(r[TRAIN[0]:TRAIN[1]]); te = E.stats(r[TEST[0]:])
    full = E.stats(r["2018-03-01":])
    rows.append({"name": name, "family": family, "params": json.dumps(params),
                 **{f"tr_{k}": v for k, v in tr.items()},
                 **{f"te_{k}": v for k, v in te.items()},
                 **{f"all_{k}": v for k, v in full.items()}})

add("BTC buy&hold", "bench", {}, S.hodl(close))
add("ETH buy&hold", "bench", {}, S.hodl(close, "ETH"))
for n in (50, 100, 150, 200):
    add(f"BTC SMA{n}", "btc_trend", {"n": n}, S.sma_trend(close, n=n))
    add(f"BTC+ETH SMA{n}", "multi_trend", {"n": n}, S.multi_trend(close, n=n))
    for tv in (0.4, 0.6):
        add(f"BTC+ETH SMA{n} vt{tv}", "multi_trend_vt", {"n": n, "tv": tv}, S.multi_trend(close, n=n, target_vol=tv))
for lb, k, top, every, gate in itertools.product((14, 28, 56, 90), (3, 5, 10), (20, 40), (7,), ("btc", "breadth", "both", None)):
    add(f"Mom lb{lb} k{k} top{top} {gate}", "momentum",
        {"lb": lb, "k": k, "top": top, "gate": gate},
        S.momentum_rotation(close, vol, lookback=lb, k=k, top=top, every=every, gate=gate))
for n, thr, top in itertools.product((20, 50, 100), (0.3, 0.4, 0.5, 0.6, 0.7), (20, 40)):
    add(f"Breadth core n{n} thr{thr} top{top}", "breadth_core", {"n": n, "thr": thr, "top": top},
        S.breadth_core(close, vol, top=top, n=n, thr=thr))
    add(f"Breadth core+3 n{n} thr{thr} top{top}", "breadth_sat", {"n": n, "thr": thr, "top": top},
        S.breadth_core(close, vol, top=top, n=n, thr=thr, sat_k=3))

df = pd.DataFrame(rows)
df.to_csv(E.ROOT / "results" / "grid.csv", index=False)
pd.set_option("display.width", 250); pd.set_option("display.max_rows", 200)
cols = ["name", "tr_CAGR", "tr_Sharpe", "tr_MaxDD", "te_CAGR", "te_Sharpe", "te_MaxDD"]
print(df[df.family == "bench"][cols].round(2))
for fam, g in df.groupby("family"):
    print("\n==", fam, "best 5 by TRAIN Sharpe (n=%d)" % len(g))
    print(g.sort_values("tr_Sharpe", ascending=False)[cols].head(5).round(2).to_string())
    print("   family median TEST Sharpe:", round(g.te_Sharpe.median(), 2), " median TEST CAGR:", round(g.te_CAGR.median(), 2))
