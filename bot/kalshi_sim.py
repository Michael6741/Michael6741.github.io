"""Betting simulation on Kalshi's past Bitcoin/Ether markets: which rules would have made money after fees?

Data: data/kalshi/history/ (bot/kalshi_history.py downloads it on the PC) + data/extra/{BTC,ETH}_1h.csv.
Paper only. Each rule (bot/kalshi_rules.py: ~1,500 of them) bets P$10 the first time it fires on a market,
at Kalshi's real ask (or 1 - bid for NO) plus Kalshi's fee, and is paid $1 per winning contract.

No peeking: at each moment the forecaster only sees hourly prices up to that moment. Rules are picked on the
older 60% of days ("train") and judged on the newer 40% ("test") they never saw. With ~1,500 rules, some
will look great on train by luck, so a rule only "passes" if it also makes money on test, with enough bets
across enough separate settle times, and a test t-stat of 2+ counted per settle time (bets on the same
settle time share one price move, so they are not independent).

Writes data/kalshi/sim.json, data/kalshi/sim_rules.json (the rules the live paper bettors use) and
vault/Research/Kalshi betting simulation.md (rewritten by this script).

`python bot/kalshi_sim.py --weekly` (a step of the hourly bot) does nothing unless the last run is 7+ days old;
then it first tops up the history from Kalshi (a few minutes at most) and re-runs everything.
"""
from __future__ import annotations

import json
import math
import sys
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import forecaster as F  # noqa: E402
import kalshi_rules as R  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
HDIR = ROOT / "data" / "kalshi" / "history"
OUT = ROOT / "data" / "kalshi" / "sim.json"
RULES_OUT = ROOT / "data" / "kalshi" / "sim_rules.json"
NOTE = ROOT / "vault" / "Research" / "Kalshi betting simulation.md"
STAKE = 10.0
TRAIN_FRAC = 0.6
PASS = dict(min_test_bets=30, min_test_events=10, min_t=2.0)


# ------------------------------------------------------------------ fast forecaster (same maths as F.prob_above)
class Fast:
    def __init__(self, coin):
        h = F.load_hourly(coin)
        self.t = np.array([x[0].timestamp() for x in h])
        self.c = np.array([x[1] for x in h])
        self.hour = np.array([x[0].hour for x in h])
        r = np.r_[np.nan, np.log(self.c[1:] / self.c[:-1])]
        sq = np.nan_to_num(r * r)
        cs = np.r_[0, np.cumsum(sq)]
        n = len(self.c)
        idx = np.arange(n)

        def mean_last(k):     # mean of the last k squared returns ending at bar i (needs i >= k)
            return np.where(idx >= k, (cs[idx + 1] - cs[np.maximum(idx + 1 - k, 0)]) / k, np.nan)
        self.rv = [mean_last(24), mean_last(168), mean_last(720)]
        # 60 daily moves (00:00 UTC closes) up to each bar, for the long-horizon bell curve
        d_idx = np.where(self.hour == 0)[0]
        ch = np.diff(np.log(self.c[d_idx]))
        # per bar: position among daily closes
        pos = np.searchsorted(d_idx, idx, side="right")          # number of daily closes at or before i
        sd_by_pos = np.full(len(d_idx) + 1, np.nan)
        for k in range(1, len(d_idx) + 1):
            m = ch[max(0, k - 61):k - 1]                         # moves among the last 61 closes
            if len(m) >= 30:
                sd_by_pos[k] = np.std(m, ddof=1)
        self.dsd = sd_by_pos[pos]
        self.P = F._params().get(coin, {})
        q = (0.5 + np.arange(199)) / 200.0
        self.q = q
        self.zq = {k: np.array(v["z_tail"]) for k, v in self.P.items() if v.get("z_tail")}
        zb = self.P.get("168h_4h", {}).get("z_base")
        self.zbase = np.array(zb) if zb else None
        # hour-of-day pattern over the last 365 days (F.hour_pattern), via running sums per start hour
        okp = np.r_[False, np.diff(self.t) == 3600]
        start_h = (self.hour - 1) % 24
        self.hs = np.zeros((24, n + 1))
        self.hc = np.zeros((24, n + 1))
        for hh in range(24):
            m = okp & (start_h == hh)
            self.hs[hh, 1:] = np.cumsum(np.where(m, sq, 0.0))
            self.hc[hh, 1:] = np.cumsum(m)
        self._pat = {}

    def pattern(self, i):
        """F.hour_pattern(hourly[:i+1]) for bar i (cached)."""
        if i not in self._pat:
            lo = max(1, i - 8759)                    # pairs (k-1, k) for k in lo..i
            sums = self.hs[:, i + 1] - self.hs[:, lo]
            cnts = self.hc[:, i + 1] - self.hc[:, lo]
            if cnts.min() < 200:
                self._pat[i] = None
            else:
                v = sums / cnts
                self._pat[i] = v / v.mean()
        return self._pat[i]

    def index(self, ts):
        return np.searchsorted(self.t, ts, side="right") - 1     # last bar that ended at or before ts

    def prob_above(self, i, strike, close_ts):
        i, strike, close_ts = np.asarray(i), np.asarray(strike, float), np.asarray(close_ts, float)
        spot, t0 = self.c[i], self.t[i]
        hours = (close_ts - t0) / 3600
        gap = np.log(strike / spot)
        out = np.full(i.shape, np.nan)
        # long horizon (> 48h): bell curve from 60 daily moves
        lng = hours > 48
        sd = self.dsd[i] * np.sqrt(np.maximum(hours, 0) / 24)
        z = gap / sd
        if self.zbase is not None:
            plong = np.clip(1 - np.interp(z, self.zbase, self.q, left=0.0025, right=0.9975), 0.003, 0.997)
        else:
            plong = np.clip(1 - 0.5 * (1 + np.vectorize(math.erf)(z / math.sqrt(2))), 0.005, 0.995)
        out = np.where(lng, plong, out)
        for key, sel in (("1h_1h", (hours > 0) & (hours <= 6)), ("24h_1h", (hours > 6) & (hours <= 48))):
            p = self.P.get(key)
            if not p or not sel.any():
                continue
            w = p["har_weights"]
            var = w[0] * self.rv[0][i] + w[1] * self.rv[1][i] + w[2] * self.rv[2][i]
            fac = np.ones(i.shape)
            if key == "1h_1h":
                nn = np.maximum(1, np.rint(hours)).astype(int)
                fac = np.array([1.0 if (b > 24 or self.pattern(a) is None) else
                                self.pattern(a)[(self.hour[a] + np.arange(b)) % 24].mean()
                                for a, b in zip(i.ravel(), nn.ravel())]).reshape(i.shape)
            s = np.sqrt(var * np.maximum(hours, 0) * fac)
            cdf = np.interp(gap / s, self.zq[key], self.q, left=0.0025, right=0.9975)
            out = np.where(sel, np.clip(1 - cdf, 0.003, 0.997), out)
        out = np.where((i >= 720) & (hours > 0), out, np.nan)
        return out


def check_fast(n=150):
    """The fast copy must agree with bot/forecaster.py (it is rebuilt from the same maths): largest gap seen."""
    import random
    from datetime import timedelta
    random.seed(7)
    worst = 0.0
    for coin in ("BTC", "ETH"):
        fx, h = Fast(coin), F.load_hourly(coin)
        for _ in range(n):
            i = random.randint(len(h) - 24 * 120, len(h) - 1)
            hrs = random.choice([0.5, 1, 3, 6, 12, 24, 47, 72, 120])
            k = h[i][1] * random.uniform(0.96, 1.04)
            w = h[i][0] + timedelta(hours=hrs)
            a = F.prob_above(coin, k, w, h[:i + 1])
            if a is not None:
                worst = max(worst, abs(a - fx.prob_above(np.array([i]), [k], [w.timestamp()])[0]))
    return worst


# ------------------------------------------------------------------ snapshots
def load():
    m = pd.concat([pd.read_csv(f, dtype={"floor": float, "cap": float}) for f in sorted(HDIR.glob("markets-*.csv.gz"))])
    m = m.drop_duplicates("ticker")
    c = pd.concat([pd.read_csv(f) for f in sorted(HDIR.glob("candles-*.csv.gz"))]).drop_duplicates(["ticker", "ts_utc"])
    d = c.merge(m, on="ticker")
    epoch = pd.Timestamp(0, tz="UTC")
    d["ts"] = ((pd.to_datetime(d["ts_utc"], utc=True) - epoch).dt.total_seconds()).astype("int64")
    d["close_ts"] = ((pd.to_datetime(d["close_utc"], utc=True) - epoch).dt.total_seconds()).astype("int64")
    d = d[d["ts"] < d["close_ts"]].copy()
    d["hours"] = (d["close_ts"] - d["ts"]) / 3600
    d["y"] = (d["result"] == "yes").astype(float)
    return d.sort_values(["ticker", "ts"]).reset_index(drop=True)


def features(d):
    d["p"] = np.nan
    d["ret1"] = np.nan
    d["ret4"] = np.nan
    for coin in ("BTC", "ETH"):
        sel = d["coin"] == coin
        if not sel.any():
            continue
        fx = Fast(coin)
        i = fx.index(d.loc[sel, "ts"].values)
        ok = i >= 4
        i = np.maximum(i, 4)
        k = d.loc[sel, "kind"].values
        fl, cp, ct = d.loc[sel, "floor"].values, d.loc[sel, "cap"].values, d.loc[sel, "close_ts"].values
        pa = fx.prob_above(i, np.where(np.isnan(fl), 1.0, fl), ct)
        pc = fx.prob_above(i, np.where(np.isnan(cp), 1.0, cp), ct)
        p = np.where(k == "above", pa, np.where(k == "below", 1 - pc, np.maximum(pa - pc, 0)))
        d.loc[sel, "p"] = np.where(ok, p, np.nan)
        d.loc[sel, "ret1"] = np.where(ok, fx.c[i] / fx.c[i - 1] - 1, np.nan)
        d.loc[sel, "ret4"] = np.where(ok, fx.c[i] / fx.c[i - 4] - 1, np.nan)
    return d


# ------------------------------------------------------------------ run one rule
def bets_for(rule, d):
    side = R.decide(rule, d["p"].values, d["bid"].values, d["ask"].values, d["hours"].values, d["kind"].values,
                    d["ret1"].values, d["ret4"].values)
    hit = side != 0
    if not hit.any():
        return None
    b = d.loc[hit, ["ticker", "event", "coin", "kind", "ts", "close_ts", "bid", "ask", "y", "p", "hours"]].copy()
    b["side"] = side[hit]
    b = b.drop_duplicates("ticker")                 # one bet per market: the first moment the rule fires
    px = np.where(b["side"] > 0, b["ask"], 1 - b["bid"])
    n = np.floor(STAKE / px)
    fee = np.ceil(np.round(R.FEE * n * px * (1 - px) * 100, 6)) / 100
    win = np.where(b["side"] > 0, b["y"], 1 - b["y"])
    b["cost"] = n * px + fee
    b["profit"] = n * win - b["cost"]
    b["win"] = win
    return b[n > 0]


def stats(b):
    if b is None or not len(b):
        return dict(bets=0, events=0, profit=0.0, roi=None, hit=None, t=None)
    ev = b.groupby("event")["profit"].sum()
    t = float(ev.mean() / (ev.std(ddof=1) / math.sqrt(len(ev)))) if len(ev) > 2 and ev.std(ddof=1) > 0 else None
    return dict(bets=int(len(b)), events=int(len(ev)), profit=round(float(b["profit"].sum()), 2),
                roi=round(float(b["profit"].sum() / b["cost"].sum()), 4), hit=round(float(b["win"].mean()), 3),
                t=None if t is None else round(t, 2))


def main():
    if "--weekly" in sys.argv:
        try:
            last = datetime.fromisoformat(json.loads(OUT.read_text(encoding="utf-8"))["updated_utc"])
            if (datetime.now(timezone.utc) - last).days < 7:
                print("kalshi sim: ran less than a week ago, nothing to do")
                return
        except (OSError, ValueError, KeyError):
            pass
        try:
            import kalshi_history
            kalshi_history.main(days=60, minutes=4)
        except Exception as e:
            print("kalshi history top-up failed (Kalshi may be unreachable here):", e)
    if not list(HDIR.glob("markets-*.csv.gz")):
        print("no Kalshi history yet: run the 'Kalshi history' workflow first")
        return
    gap = check_fast()
    print(f"fast forecaster vs bot/forecaster.py: largest difference {gap:.2e}")
    if gap > 1e-3:
        raise SystemExit("the fast forecaster no longer matches bot/forecaster.py: update Fast in kalshi_sim.py")
    d = features(load())
    d = d[(d["bid"] > 0) & (d["ask"] < 1)].reset_index(drop=True)
    days = sorted(pd.to_datetime(d["close_ts"], unit="s").dt.strftime("%Y-%m-%d").unique())
    split_day = days[int(len(days) * TRAIN_FRAC)] if len(days) > 4 else days[-1]
    split_ts = int(pd.Timestamp(split_day, tz="UTC").timestamp())
    train, test = d[d["close_ts"] < split_ts], d[d["close_ts"] >= split_ts]
    print(f"{d['ticker'].nunique()} markets, {len(d)} price snapshots, {len(days)} days; test from {split_day}")
    # how good is the forecaster vs Kalshi's own price on every snapshot (not only bets)?
    v = d.dropna(subset=["p"])
    mid = (v["bid"] + v["ask"]) / 2
    brier = dict(n=int(len(v)), forecaster=round(float(((v["p"] - v["y"]) ** 2).mean()), 4),
                 kalshi=round(float(((mid - v["y"]) ** 2).mean()), 4))
    rows = []
    for r in R.grid():
        tr, te = stats(bets_for(r, train)), stats(bets_for(r, test))
        rows.append(dict(rule=r, label=R.label(r), train=tr, test=te))
    ok_train = [x for x in rows if x["train"]["bets"] >= 50]
    ok_train.sort(key=lambda x: (x["train"]["roi"] or -9), reverse=True)
    seen, uniq = set(), []                 # rules that placed exactly the same bets (e.g. ranges never fired) show once
    for x in ok_train:
        k = json.dumps([x["train"], x["test"]], sort_keys=True)
        if k not in seen:
            seen.add(k)
            uniq.append(x)
    ok_train = uniq
    for x in rows:
        te = x["test"]
        x["passes"] = bool(x["train"]["bets"] >= 50 and (x["train"]["profit"] or 0) > 0 and te["profit"] > 0 and
                           te["bets"] >= PASS["min_test_bets"] and te["events"] >= PASS["min_test_events"] and
                           (te["t"] or 0) >= PASS["min_t"])
    passed = sorted([x for x in rows if x["passes"]], key=lambda x: x["test"]["roi"], reverse=True)
    tested = [x for x in rows if x["test"]["bets"] >= PASS["min_test_bets"]]
    pos_test = sum(1 for x in tested if x["test"]["profit"] > 0)
    # what our current live bettor (forecaster, 3c edge, 5-95c) would have done
    live = dict(family="model", hmin=0.25, hmax=1e9, kinds=["above", "below", "range"], edge=0.03, lo=0.05, hi=0.95,
                side="both", blend=0.0)
    live_res = dict(label="Our live 'Forecaster' bettor's rule", train=stats(bets_for(live, train)),
                    test=stats(bets_for(live, test)))
    # the picks for live paper betting: rules that passed; if none, the best-on-train rule that also made money on
    # test, clearly marked unproven
    picks = [dict(name=f"Sim pick {k + 1}", status="passed", **x) for k, x in enumerate(passed[:3])]
    if not picks:
        cand = [x for x in ok_train[:50] if x["test"]["profit"] > 0 and x["test"]["bets"] >= PASS["min_test_bets"]
                and x["test"]["events"] >= PASS["min_test_events"]]
        picks = [dict(name="Sim candidate", status="unproven", **x) for x in cand[:1]]
    out = dict(updated_utc=datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S+00:00"),
               data=dict(markets=int(d["ticker"].nunique()), events=int(d["event"].nunique()), snapshots=int(len(d)),
                         first_day=days[0], last_day=days[-1], test_from=split_day,
                         by_series=d.groupby("series")["ticker"].nunique().to_dict()),
               brier_all_snapshots=brier, rules_tried=len(rows), rules_with_test_bets=len(tested),
               rules_positive_on_test=pos_test, pass_bar=PASS, live_rule=live_res,
               passed=[dict(label=x["label"], train=x["train"], test=x["test"]) for x in passed[:20]],
               top_on_train=[dict(label=x["label"], train=x["train"], test=x["test"]) for x in ok_train[:20]],
               picks=[dict(name=p["name"], status=p["status"], label=p["label"], train=p["train"], test=p["test"])
                      for p in picks])
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(out, indent=1, default=float), encoding="utf-8")
    RULES_OUT.write_text(json.dumps([dict(name=p["name"], status=p["status"], label=p["label"], rule=p["rule"])
                                     for p in picks], indent=1), encoding="utf-8")
    write_note(out)
    print(json.dumps({k: out[k] for k in ("data", "brier_all_snapshots", "rules_tried", "rules_positive_on_test",
                                          "rules_with_test_bets", "live_rule", "picks")}, indent=1))
    print("passed:", len(passed))


def _row(x):
    def f(s):
        if not s["bets"]:
            return "no bets"
        return (f"{s['bets']} bets / {s['events']} settle times, {s['hit'] * 100:.0f}% won, "
                f"{s['roi'] * 100:+.1f}% return, t {s['t'] if s['t'] is not None else '–'}")
    return f"| {x['label']} | {f(x['train'])} | {f(x['test'])} |"


def write_note(o):
    D = o["data"]
    b = o["brier_all_snapshots"]
    L = ["---", "type: research", f"updated: {o['updated_utc'][:10]}", "tags: [research, kalshi, forecasting]", "---",
         "# Kalshi betting simulation", "",
         "*Rewritten by `bot/kalshi_sim.py` each time the simulation runs: hand edits here are lost.*", "",
         f"Replayed {D['markets']:,} settled Kalshi Bitcoin/Ether markets ({D['events']:,} settle times, "
         f"{D['first_day']} to {D['last_day']}) at Kalshi's real bid and ask, with fees. {o['rules_tried']:,} betting "
         f"rules were tried; each bets P$10 the first time it fires on a market. Rules were chosen on days before "
         f"{D['test_from']} and judged on the days after, which they never saw.", "",
         "## The answer", ""]
    if o["passed"]:
        L.append(f"- **{len(o['passed'])} rule(s) passed** the bar (made money on the unseen days, "
                 f"{o['pass_bar']['min_test_bets']}+ bets over {o['pass_bar']['min_test_events']}+ settle times, "
                 f"t-stat {o['pass_bar']['min_t']}+). With this many rules tried, expect a few to pass by luck: "
                 "they now bet on paper live, which is the real test.")
    else:
        L.append("- **No rule passed the bar.** Nothing made money reliably on the unseen days once fees and "
                 "the spread were paid.")
    L.append(f"- {o['rules_positive_on_test']} of {o['rules_with_test_bets']} rules with enough bets made money on "
             "the unseen days. Without fees, luck alone would give about half; the fee and spread push most rules below zero.")
    L.append(f"- Kalshi's own price vs our forecaster on every price snapshot ({b['n']:,}): Brier {b['kalshi']} "
             f"for Kalshi, {b['forecaster']} for the forecaster (lower is better).")
    lv = o["live_rule"]
    L += ["", "| Rule | Chosen on (older days) | Judged on (newer days) |", "|---|---|---|", _row(lv)]
    L += ["", "## Best rules on the older days, and what they did next", "",
          "| Rule | Older days | Newer days |", "|---|---|---|"] + [_row(x) for x in o["top_on_train"][:10]]
    if o["passed"]:
        L += ["", "## Rules that passed", "", "| Rule | Older days | Newer days |", "|---|---|---|"] + \
             [_row(x) for x in o["passed"][:10]]
    L += ["", "## Now betting on paper", ""]
    if o["picks"]:
        for p in o["picks"]:
            L.append(f"- **{p['name']}** ({p['status']}): {p['label']}. Shown with the other bettors in "
                     "[[Kalshi paper bets]].")
    else:
        L.append("- None: no rule did well enough on the unseen days to be worth watching.")
    L += ["", "## Caveats", "",
          "- Prices are Kalshi's best bid/ask at the end of each hour (the first minutes for hourly markets), "
          "not every tick, and assume our P$10 would fill at that price.",
          "- Bets on one settle time share one price move: a single big day can make a rule look good.",
          "- Paper only. A rule that passes still needs the demo-bot bar in [[Kalshi demo bot]] and Mikey's yes.",
          "", "Related: [[Kalshi paper bets]] · [[Kalshi crypto markets]] · [[BTC and ETH forecaster]] · "
          "[[Forecast lab (Dec 2026)]] · [[Home]]", ""]
    NOTE.parent.mkdir(parents=True, exist_ok=True)
    NOTE.write_text("\n".join(L), encoding="utf-8")


if __name__ == "__main__":
    main()
