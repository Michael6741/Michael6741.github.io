import itertools, sys, json
import pandas as pd, numpy as np
sys.path.insert(0, str(__import__("pathlib").Path(__file__).parent))
import engine as E, strategies as S
close, vol = E.load()
TR = ("2018-03-01", "2021-12-31"); TE = "2022-01-01"
rows = []
def add(name, w, long_tr="2015-03-01"):
    r = E.run(w, close)
    tr = E.stats(r[TR[0]:TR[1]]); te = E.stats(r[TE:])
    rows.append(dict(name=name, tr_CAGR=tr["CAGR"], tr_Sh=tr["Sharpe"], tr_DD=tr["MaxDD"],
                     te_CAGR=te["CAGR"], te_Sh=te["Sharpe"], te_DD=te["MaxDD"],
                     turnover=(w.diff().abs().sum(axis=1)[TR[0]:].mean() * 365)))
for syms in (("BTC",), ("BTC", "ETH")):
    for lengths in ((50,), (20, 50, 100, 150, 200), (10, 20, 50, 100, 200), (50, 100, 200)):
        for tv in (None, 0.4, 0.6):
            for bn in (None, 50):
                for tilt in ((False, True) if len(syms) == 2 else (False,)):
                    add(f"{'+'.join(syms)} L{lengths} tv{tv} br{bn} tilt{tilt}",
                        S.ensemble(close, vol, syms, lengths, tv, breadth_n=bn, rel_tilt=tilt))
df = pd.DataFrame(rows); pd.set_option("display.width", 250); pd.set_option("display.max_rows", 200)
print(df.sort_values("tr_Sh", ascending=False).round(2).to_string())
