"""Kalshi hourly / daily / weekly BTC-ETH "above $X" markets: the same campaign as kalshi15_campaign.py. PAPER ONLY.

Uses data/kalshi/history/ (kalshi_history.py: markets near the settle price + Kalshi's bid/ask while open) and
Coinbase hourly prices (data/extra/{BTC,ETH}_1h.csv). Each market gives one betting chance per time-to-close bucket:
the first quote with that much time left. Rules: 14 price bands x 4 horizons x 7 filters per coin, a 60/40 time split,
a fair-game copy (results re-drawn from Kalshi's last quote before the close) to count passes by luck, and the
week-by-week learning bot (540 settings) from kalshi15_campaign.

Caveat: the history keeps only strikes near where the price SETTLED (a peek at the answer, see
[[Lesson - Picking the busiest strikes peeks at the answer]]). To limit that, only strikes within 1% (hourly) or
2.5% (longer) of the price AT BET TIME are used, well inside the kept range unless the price moved a lot.
"""
from __future__ import annotations

import glob
import json
import math
import sys
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kalshi15_campaign as C  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
HDIR = ROOT / "data" / "kalshi" / "history"
OUT = ROOT / "results" / "kalshi_hourly_campaign.json"
HORIZONS = [("about 1 hour", 0, 1.5), ("1.5-6 hours", 1.5, 6), ("6-24 hours", 6, 24), ("1-7 days", 24, 200)]
FILTERS = ["any", "near the line", "mid distance", "far from line", "US day", "night/Asia", "weekend"]


def load():
    m = pd.concat(pd.read_csv(f) for f in sorted(glob.glob(str(HDIR / "markets-*.csv.gz"))))
    c = pd.concat(pd.read_csv(f) for f in sorted(glob.glob(str(HDIR / "candles-*.csv.gz"))))
    m = m[(m.kind == "above") & m.result.isin(["yes", "no"])].drop_duplicates("ticker")
    c = c.dropna(subset=["bid", "ask"]).merge(m[["ticker", "coin", "floor", "open_utc", "close_utc", "result"]], on="ticker")
    for k in ("ts_utc", "open_utc", "close_utc"):
        c[k] = pd.to_datetime(c[k], utc=True)
    c["h_left"] = (c.close_utc - c.ts_utc).dt.total_seconds() / 3600
    c = c[(c.h_left > 0.05)].sort_values(["ticker", "ts_utc"])
    last = c.groupby("ticker").tail(1).set_index("ticker")
    c["mid_last"] = c.ticker.map((last.bid + last.ask) / 2)
    rows = []
    for name, lo, hi in HORIZONS:
        s = c[(c.h_left > lo) & (c.h_left <= hi)].groupby("ticker").head(1).copy()
        s["horizon"] = name
        rows.append(s)
    o = pd.concat(rows, ignore_index=True)
    spots = {}
    for coin in ("BTC", "ETH"):
        px = pd.read_csv(ROOT / "data" / "extra" / f"{coin}_1h.csv", usecols=["time", "close"])
        px["t"] = pd.to_datetime(px.time, utc=True) + pd.Timedelta(hours=1)          # an hourly bar is known at its end
        px = px.sort_values("t")
        px["ret"] = np.log(px.close).diff()
        px["vol"] = px.ret.rolling(24 * 14).std()
        spots[coin] = px[["t", "close", "vol"]]
    out = []
    for coin, g in o.groupby("coin"):
        g = pd.merge_asof(g.sort_values("ts_utc"), spots[coin], left_on="ts_utc", right_on="t", direction="backward")
        out.append(g)
    o = pd.concat(out, ignore_index=True).dropna(subset=["close", "vol"])
    o["dist"] = (o.floor / o.close - 1).abs()
    o = o[np.where(o.horizon == "about 1 hour", o.dist < 0.01, o.dist < 0.025)]
    o["z"] = np.log(o.close / o.floor) / (o.vol * np.sqrt(o.h_left.clip(lower=0.25)))
    return o.sort_values("ts_utc").reset_index(drop=True)


def build(o, up):
    ya, yb = o.ask.to_numpy(float), o.bid.to_numpy(float)
    na = 1 - yb
    py, pn = C.profit_vec(ya, up), C.profit_vec(na, ~up)
    h = o.ts_utc.dt.hour.to_numpy()
    az = np.abs(o.z.to_numpy())
    fm = {"any": np.ones(len(o), bool), "near the line": az < 0.5, "mid distance": (az >= 0.5) & (az < 1.5), "far from line": az >= 1.5,
          "US day": (h >= 13) & (h < 21), "night/Asia": (h >= 1) & (h < 13), "weekend": (o.ts_utc.dt.weekday >= 5).to_numpy()}
    names, specs, rows = [], [], []
    for hz, _, _ in HORIZONS:
        hm = (o.horizon == hz).to_numpy()
        for lo, hi in C.BANDS:
            iy, ino = (ya >= lo) & (ya < hi), (na >= lo) & (na < hi) & ~((ya >= lo) & (ya < hi))
            prof = np.where(iy, py, np.where(ino, pn, np.nan))
            for f in FILTERS:
                names.append(f"{hz}: buy the side priced {lo*100:g}-{hi*100:g}c" + ("" if f == "any" else f", {f}"))
                specs.append((hz, lo, hi, f))
                rows.append(np.where(hm & fm[f], prof, np.nan))
    return names, specs, np.vstack(rows)


def main():
    o = load()
    out = {"made": datetime.now(timezone.utc).isoformat(timespec="seconds"), "coins": {}}
    for coin, g in o.groupby("coin"):
        g = g.reset_index(drop=True)
        up = (g.result == "yes").to_numpy()
        mid = g.mid_last.fillna(0.5).to_numpy()
        fair = np.random.default_rng(23).random(len(g)) < mid
        day = g.ts_utc.dt.strftime("%Y-%m-%d").to_numpy()
        days = sorted(set(day))
        train = day < days[int(len(days) * 0.6)]
        A = {"week": ((g.ts_utc - g.ts_utc.min()).dt.days // 7).to_numpy()}
        names, specs, P = build(g, up)
        _, _, PF = build(g, fair)
        res, passed = C.grid(P, train)
        _, lucky = C.grid(PF, train)
        wf, wff = C.walk_forward(P, A, specs), C.walk_forward(PF, A, specs)
        rois = np.array([x["roi"] for x in wf if x["roi"] is not None])
        frois = np.array([x["roi"] for x in wff if x["roi"] is not None])
        hz = {}
        for name, _, _ in HORIZONS:
            sel = (g.horizon == name).to_numpy()
            hz[name] = {"chances": int(sel.sum()),
                        "kalshi_brier": round(float(((((g.bid + g.ask) / 2).to_numpy()[sel] - up[sel]) ** 2).mean()), 4) if sel.any() else None}
        order = sorted(range(len(res)), key=lambda i: -(res[i][3] / (C.STAKE * res[i][2])) if res[i][2] >= 100 else 9)
        c = out["coins"][coin] = {
            "chances": len(g), "first": str(g.ts_utc.min()), "last": str(g.ts_utc.max()), "weeks": int(A["week"].max()) + 1,
            "horizons": hz,
            "grid": {"rules": len(res), "passed": passed, "passed_by_luck": lucky,
                     "passed_rules": [{"rule": names[i], "test_n": res[i][2], "test_profit": round(res[i][3], 2),
                                       "train_profit": round(res[i][1], 2), "test_lo95": round(res[i][4], 3)} for i in range(len(res)) if res[i][5]],
                     "best_test": [{"rule": names[i], "test_n": res[i][2], "test_roi": round(res[i][3] / (C.STAKE * res[i][2]), 4),
                                    "train_roi": round(res[i][1] / (C.STAKE * max(1, res[i][0])), 4)} for i in order[:10]]},
            "walk_forward": {"settings": len(wf), "median_roi": round(float(np.median(rois)), 4), "share_profitable": round(float((rois > 0).mean()), 3),
                             "fair_game_median_roi": round(float(np.median(frois)), 4),
                             "fair_game_share_profitable": round(float((frois > 0).mean()), 3),
                             "best": sorted((x for x in wf if x["bets"] >= 200), key=lambda x: -x["roi"])[:8]}}
        print(f"{coin}: {len(g)} betting chances, {c['weeks']} weeks; grid {passed} passed of {len(res)} (luck {lucky}); "
              f"walk-forward median {c['walk_forward']['median_roi']:+.2%}, {c['walk_forward']['share_profitable']:.0%} profitable "
              f"(fair {c['walk_forward']['fair_game_median_roi']:+.2%}, {c['walk_forward']['fair_game_share_profitable']:.0%})")
        for x in c["grid"]["passed_rules"]:
            print("   pass:", x)
    OUT.write_text(json.dumps(out, indent=1, default=str), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
