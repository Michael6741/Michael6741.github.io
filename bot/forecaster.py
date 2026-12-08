"""The BTC/ETH forecaster: "what is the chance the price is above $X at time T?"

Built from the forecast lab (bot/forecast_lab.py, notes in vault/Research/Forecast lab (Dec 2026).md). In plain words:
1. Measure how jumpy the price has been, mixing the last day, week and month of hourly moves
   (a "HAR blend"; the mix was fit on past data by the lab).
2. Adjust for the hour of day, re-measured from the last 365 days: lately hourly moves are about 1.5x the
   average around the US stock market open (13:00-16:00 UTC) and about 0.7x in the quiet hours.
3. Turn that into a chance using the shape of real past moves (fat tails), not a textbook bell curve.
4. It does NOT guess direction: the lab found no signal that reliably beats a coin flip at these horizons.

For questions more than 2 days away the lab found nothing better than the last 60 daily moves, so the
forecaster uses those, with the real-tail shape of past weekly moves instead of a bell curve.

Settings are frozen in results/forecast_params.json (written by the lab, on training years only).
"""
from __future__ import annotations

import csv
import json
import math
from bisect import bisect_right
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PARAMS = ROOT / "results" / "forecast_params.json"
NAME = "BTC/ETH Forecaster"


def load_hourly(coin):
    """[(utc datetime of the bar's END, close)] from data/extra/{coin}_1h.csv (bar labels are bar starts)."""
    out = []
    try:
        with open(ROOT / "data" / "extra" / f"{coin}_1h.csv", encoding="utf-8", newline="") as f:
            for r in csv.DictReader(f):
                try:
                    t = datetime.fromisoformat(r["time"][:19]).replace(tzinfo=timezone.utc) + timedelta(hours=1)
                    out.append((t, float(r["close"])))
                except (KeyError, ValueError):
                    pass
    except OSError:
        pass
    return sorted(out)


def _params():
    try:
        return json.loads(PARAMS.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def _phi(z):
    return 0.5 * (1 + math.erf(z / math.sqrt(2)))


def _tail_prob(z_q, z):
    """Chance a standardised move ends above z, read off the lab's 199 percentiles of real past moves."""
    i = bisect_right(z_q, z)
    if i == 0:
        return 0.997
    if i >= len(z_q):
        return 0.003
    lo, hi = z_q[i - 1], z_q[i]
    frac = (z - lo) / (hi - lo) if hi > lo else 0.0
    cdf = (0.5 + (i - 1) + frac) / 200.0     # percentiles are 0.5, 1.0, ... 99.5
    return min(0.997, max(0.003, 1 - cdf))


def hour_pattern(hourly):
    """How jumpy each hour of the day (UTC, by the hour the bar starts) was over the last 365 days, vs the
    average hour, as variance ratios. Re-measured live because it drifts (the US-open bump grew after 2023)."""
    last = hourly[-8761:]
    sums, cnts = [0.0] * 24, [0] * 24
    for (t0, a), (t1, b) in zip(last, last[1:]):
        if a > 0 and b > 0 and (t1 - t0).total_seconds() == 3600:
            h = (t1 - timedelta(hours=1)).hour          # the bar that ended at t1 started an hour earlier
            sums[h] += math.log(b / a) ** 2
            cnts[h] += 1
    if min(cnts) < 200:
        return None
    v = [s_ / c for s_, c in zip(sums, cnts)]
    m = sum(v) / 24
    return [x / m for x in v]


def prob_above(coin, strike, when, hourly=None, daily=None):
    """Chance that `coin` is above `strike` at datetime `when` (UTC). None if data is missing or stale."""
    hourly = hourly if hourly is not None else load_hourly(coin)
    if len(hourly) < 24 * 30:
        return None
    now, spot = hourly[-1]
    if (datetime.now(timezone.utc) - now).total_seconds() > 6 * 3600 and when > datetime.now(timezone.utc):
        return None                                   # hourly prices are stale: don't pretend
    hours = (when - now).total_seconds() / 3600
    if hours <= 0:
        return None
    gap = math.log(strike / spot)
    P = _params().get(coin, {})
    if hours > 48 or not P:
        # long horizon: bell curve from the last 60 daily moves (the lab found nothing better)
        closes = [c for t, c in hourly if t.hour == 0][-61:]
        if daily:
            closes = [v for _, v in daily][-61:]
        ch = [math.log(b / a) for a, b in zip(closes, closes[1:]) if a > 0 and b > 0]
        if len(ch) < 30:
            return None
        m = sum(ch) / len(ch)
        sd = math.sqrt(sum((c - m) ** 2 for c in ch) / (len(ch) - 1)) * math.sqrt(hours / 24)
        z_base = P.get("168h_4h", {}).get("z_base")
        if z_base:                                    # real-tail shape of past weekly moves
            return _tail_prob(z_base, gap / sd)
        return min(0.995, max(0.005, 1 - _phi(gap / sd)))
    key = "1h_1h" if hours <= 6 else "24h_1h"
    p = P.get(key)
    if not p:
        return None
    r = [math.log(b[1] / a[1]) for a, b in zip(hourly[-721:], hourly[-720:]) if a[1] > 0 and b[1] > 0]
    sq = [x * x for x in r]
    rv_d, rv_w, rv_m = (sum(sq[-n:]) / len(sq[-n:]) for n in (24, 168, 720))
    w = p["har_weights"]
    var_bar = w[0] * rv_d + w[1] * rv_w + w[2] * rv_m
    # hour-of-day pattern: the next `hours` hours, relative to an average hour (from the 1-hour study)
    pat = hour_pattern(hourly)
    n = max(1, round(hours))
    fac = 1.0
    if pat and n <= 24:
        fac = sum(pat[(now.hour + j) % 24] for j in range(n)) / n
    if key == "24h_1h":
        fac = 1.0          # the 1-day model was fit without the hour pattern
    sd = math.sqrt(var_bar * hours * fac)
    if sd <= 0:
        return None
    return _tail_prob(p["z_tail"], gap / sd)


def ladder(coin, when, n=9, hourly=None):
    """A Kalshi-style ladder: strikes around the current price, with the forecaster's chance of 'above' each."""
    hourly = hourly if hourly is not None else load_hourly(coin)
    if not hourly:
        return []
    spot = hourly[-1][1]
    step = {"BTC": 250.0, "ETH": 10.0}[coin]
    hours = max(1.0, (when - hourly[-1][0]).total_seconds() / 3600)
    width = spot * 0.006 * math.sqrt(hours)              # ~ one typical hourly move, scaled by time
    step = max(step, round(width / step) * step)
    mid = round(spot / step) * step
    rows = []
    for k in range(-(n // 2), n // 2 + 1):
        x = mid + k * step
        p = prob_above(coin, x, when, hourly)
        if p is not None:
            rows.append(dict(strike=x, p_above=round(p, 4)))
    return rows
