"""Ideas-inbox review (Dec 2026): tests the four ideas waiting in vault/Ideas against Twin Trend.

  1. Faster exit in crashes      leave early when price falls well below its recent high or its 20-day average
  2. Halving cycle as a filter   cut Twin Trend's risk budget late in the 4-year halving cycle
  3. MVRV as a vote              trim when BTC looks expensive on MVRV, or take a starter position when cheap
  4. Similar past markets        starter position / early trim from walk-forward analogs (like Market now)

Every variant is an add-on to Twin Trend's own weights, judged on 2019 onwards with the same rule as
every other change (team.beats): Sharpe +0.10, worst drop no more than 5 points deeper, and still better
with triple costs and when trading a day late. Each idea is tried at several nearby settings, and the
best one is also checked in two halves (2019-22, 2023-26) so one lucky stretch can't carry it.

Run:  python3 bot/review_ideas.py   -> results/idea_review.json
"""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import agents as A  # noqa: E402
import market as MK  # noqa: E402
import team as T  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
HALVES = (("2019-01-01", "2022-12-31"), ("2023-01-01", None))


def load():
    close = pd.DataFrame({c: MK.load(c) for c in ("BTC", "ETH")})
    close = close[close.index >= close["BTC"].first_valid_index()].asfreq("D").ffill(limit=3)
    oc = pd.read_csv(ROOT / "data" / "history" / "btc_onchain.csv", parse_dates=[0], index_col=0)
    return close, oc.reindex(close.index).ffill(limit=3)


def vol_size(p, tv=0.4):
    rv = p.pct_change(fill_method=None).ewm(span=30).std() * np.sqrt(365)
    return (tv / rv).clip(upper=1).fillna(0)


# ---------- 1. faster exit ----------
def faster_exit(tw, close, kind, k):
    """trail: out while price is more than k below its 20-day high.
    sma20: out while price is below its 20-day average (k unused).
    crash: out for 10 days after a single-day fall of k or more."""
    w = tw.copy()
    for c in w:
        p = close[c]
        if kind == "trail":
            out = p < p.rolling(20).max() * (1 - k)
        elif kind == "sma20":
            out = p < p.rolling(20).mean()
        else:
            hit = p.pct_change(fill_method=None) <= -k
            out = hit.astype(float).rolling(10, min_periods=1).max() > 0
        w[c] = w[c] * (~out.fillna(False)).astype(float)
    return w


# ---------- 2. halving cycle ----------
def days_since_halving(index):
    h = pd.to_datetime(MK.HALVINGS)
    out = pd.Series(np.nan, index=index)
    for d in h:
        m = index >= d
        out[m] = (index[m] - d).days
    return out


def halving_filter(tw, close, start, cut):
    """From `start` days after a halving until the next one, hold only `cut` of Twin Trend's weights."""
    late = (days_since_halving(close.index) >= start).values
    return tw.mul(np.where(late, cut, 1.0), axis=0)


# ---------- 3. MVRV ----------
def mvrv_vote(tw, close, oc, mode, level):
    """trim: halve both coins while BTC MVRV is above `level` (expensive).
    starter: when MVRV is below `level` (cheap) and Twin Trend is out, hold a small vol-sized BTC position.
    MVRV is used one day late, as a live feed would be."""
    m = oc["CapMVRVCur"].shift(1)
    w = tw.copy()
    if mode == "trim":
        return w.mul(np.where(m > level, 0.5, 1.0), axis=0)
    cheap = (m < level) & (w.sum(axis=1) < 0.01)
    w["BTC"] = w["BTC"] + np.where(cheap, 0.25 * vol_size(close["BTC"]), 0.0)
    return w


# ---------- 4. analogs ----------
FEATS = ["dist50", "vol30", "dd", "mom90"]


def walk_forward_analogs(s, start="2018-01-01", k=15, gap=30):
    """For each day from `start`, the share of the k most similar earlier days (only days whose 30-day
    outcome was already known) that were higher 30 days later. Same matching as Market now."""
    f = MK.features(s)
    vals = f[FEATS].values
    fwd = f["fwd30"].values
    idx = f.index
    out = pd.Series(np.nan, index=idx)
    for i in np.where(idx >= pd.Timestamp(start))[0]:
        today = vals[i]
        if np.isnan(today).any():
            continue
        known = np.arange(i - 30)
        ok = known[~np.isnan(vals[known]).any(axis=1) & ~np.isnan(fwd[known])]
        if len(ok) < 365:
            continue
        h = vals[ok]
        ranks = h.argsort(axis=0).argsort(axis=0) / (len(h) - 1)
        tr = (h < today).mean(axis=0)
        dist = ((ranks - tr) ** 2).sum(axis=1)
        picked = []
        for j in np.argsort(dist):
            d = ok[j]
            if all(abs(d - p) >= gap for p in picked):
                picked.append(d)
            if len(picked) == k:
                break
        out.iloc[i] = float((fwd[picked] > 0).mean())
    return out


def analog_vote(tw, close, ups, hi, lo, starter=0.25):
    """Starter position when a coin is below its 50-day average but its analogs were up >= hi of the time;
    halve a held coin when its analogs were up <= lo of the time."""
    w = tw.copy()
    for c in w:
        p, up = close[c], ups[c].reindex(close.index)
        below = p < p.rolling(50).mean()
        w[c] = np.where(below & (up >= hi), w[c] + starter * vol_size(p), w[c])
        w[c] = np.where(~below & (up <= lo), w[c] * 0.5, w[c])
    tot = w.sum(axis=1)
    return w.div(tot.clip(lower=1), axis=0)


# ---------- scoring ----------
def halves(w, close):
    return [A.perf(A.bt(w[["BTC", "ETH"]], close[["BTC", "ETH"]])[a:b])["sharpe"] for a, b in HALVES]


def trades_per_year(w):
    d = w.diff().abs().sum(axis=1)["2019":]
    return float((d > 0.02).sum() / (len(d) / 365))


def main():
    close, oc = load()
    tw = T.twin(close)
    ref = T.score(tw, close)
    ref_h = halves(tw, close)
    res = {"twin": {"score": ref, "halves": ref_h, "trades_per_year": trades_per_year(tw)}, "ideas": {},
           "data": {"prices_to": str(close.index[-1].date()), "mvrv_to": str(oc["CapMVRVCur"].dropna().index[-1].date())}}
    print(f"Twin Trend        Sharpe {ref['base']['sharpe']:.2f} dd {ref['base']['max_dd']:.0%} cagr {ref['base']['cagr']:+.0%} "
          f"x3 {ref['cost3']['sharpe']:.2f} late {ref['late']['sharpe']:.2f} halves {ref_h[0]:.2f}/{ref_h[1]:.2f}")

    def add(idea, label, w):
        s = T.score(w, close)
        row = {"label": label, "score": s, "halves": halves(w, close), "beats_twin": T.beats(s, ref),
               "trades_per_year": trades_per_year(w)}
        res["ideas"].setdefault(idea, []).append(row)
        print(f"  {label:34s} Sharpe {s['base']['sharpe']:.2f} dd {s['base']['max_dd']:.0%} cagr {s['base']['cagr']:+.0%} "
              f"x3 {s['cost3']['sharpe']:.2f} late {s['late']['sharpe']:.2f} halves {row['halves'][0]:.2f}/{row['halves'][1]:.2f} "
              f"trades/yr {row['trades_per_year']:.0f} {'BEATS' if row['beats_twin'] else ''}")

    print("1. Faster exit in crashes")
    for k in (0.10, 0.15, 0.20, 0.25):
        add("Faster exit in crashes", f"trailing stop {k:.0%} below 20-day high", faster_exit(tw, close, "trail", k))
    add("Faster exit in crashes", "out below 20-day average", faster_exit(tw, close, "sma20", 0))
    for k in (0.08, 0.10, 0.15):
        add("Faster exit in crashes", f"10 days out after a {k:.0%} one-day fall", faster_exit(tw, close, "crash", k))

    print("2. Halving cycle as a filter")
    for start in (450, 540, 630, 730):
        for cut in (0.5, 0.0):
            add("Halving cycle as a filter", f"{cut:.0%} of weights from day {start}", halving_filter(tw, close, start, cut))

    print("3. MVRV as a vote")
    for lvl in (2.0, 2.5, 3.0, 3.5):
        add("Paid on-chain data for MVRV", f"halve above MVRV {lvl}", mvrv_vote(tw, close, oc, "trim", lvl))
    for lvl in (0.8, 1.0, 1.2):
        add("Paid on-chain data for MVRV", f"starter below MVRV {lvl}", mvrv_vote(tw, close, oc, "starter", lvl))

    print("4. Similar past markets (walk-forward analogs, takes a minute)")
    ups = pd.DataFrame({c: walk_forward_analogs(close[c].dropna()) for c in ("BTC", "ETH")})
    res["analog_now"] = {c: float(ups[c].dropna().iloc[-1]) for c in ups}
    for hi, lo in ((0.75, 0.25), (0.8, 0.2), (0.7, 0.3), (0.75, 0.0), (1.01, 0.25)):
        lab = (f"starter if up >= {hi:.0%}" if hi <= 1 else "no starter") + (f", trim if up <= {lo:.0%}" if lo > 0 else "")
        add("Similar past markets as a vote", lab, analog_vote(tw, close, ups, hi, lo))
    # how good were the analogs on their own? (all days 2019+, BTC)
    f = MK.features(close["BTC"].dropna())
    j = pd.DataFrame({"up": ups["BTC"], "fwd": f["fwd30"]}).dropna()["2019":]
    res["analog_hit"] = {b: {"days": int(len(g)), "up_share": float((g.fwd > 0).mean()), "median": float(g.fwd.median())}
                         for b, g in j.groupby(pd.cut(j.up, [-0.01, 0.25, 0.5, 0.75, 1.0], labels=["0-25%", "25-50%", "50-75%", "75-100%"]), observed=True)}
    print("  analog bucket -> actual next 30 days (BTC, 2019+):", json.dumps(res["analog_hit"]))

    res["updated"] = pd.Timestamp.now(tz="UTC").isoformat(timespec="seconds")
    (ROOT / "results" / "idea_review.json").write_text(json.dumps(res, indent=1, default=float))
    return res


if __name__ == "__main__":
    main()
