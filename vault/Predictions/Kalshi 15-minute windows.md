---
tags: [kalshi, predictions, generated]
---
# Kalshi 15-minute windows

*Written by `bot/kalshi15.py` every hour; hand edits are lost.* Read only: no account, no bets.

Kalshi's 15-minute markets (KXBTC15M, KXETH15M) ask whether [[Bitcoin]] or Ether ends the window at or
above Kalshi's **target price**: the 60-second average of CF Benchmarks' real-time index just before
the window opens. The final price is the same average just before it closes.
Live view: the 15-minute panel on the home page (live Kalshi inside the desktop app).

## BTC

- Windows on record: 1178 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 47 up (YES) / 49 down (NO)
- Last 7 days: 347 up / 325 down (52% up)
- Typical move last 24h: ±0.112%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-27 07:15–07:30 | $49,499.39 | $49,488.90 | -0.021% | DOWN |
| 12-27 07:00–07:15 | $49,297.47 | $49,499.39 | +0.410% | UP |
| 12-27 06:45–07:00 | $49,297.12 | $49,297.47 | +0.001% | UP |
| 12-27 06:30–06:45 | $49,217.82 | $49,297.12 | +0.161% | UP |
| 12-27 06:15–06:30 | $49,214.79 | $49,217.82 | +0.006% | UP |
| 12-27 06:00–06:15 | $49,209.19 | $49,214.79 | +0.011% | UP |
| 12-27 05:45–06:00 | $49,222.02 | $49,209.19 | -0.026% | DOWN |
| 12-27 05:30–05:45 | $49,194.56 | $49,222.02 | +0.056% | UP |

## ETH

- Windows on record: 1178 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 53 up (YES) / 43 down (NO)
- Last 7 days: 360 up / 312 down (54% up)
- Typical move last 24h: ±0.119%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-27 07:15–07:30 | $1,586.01 | $1,584.96 | -0.066% | DOWN |
| 12-27 07:00–07:15 | $1,581.13 | $1,586.01 | +0.309% | UP |
| 12-27 06:45–07:00 | $1,580.22 | $1,581.13 | +0.058% | UP |
| 12-27 06:30–06:45 | $1,576.77 | $1,580.22 | +0.219% | UP |
| 12-27 06:15–06:30 | $1,576.29 | $1,576.77 | +0.030% | UP |
| 12-27 06:00–06:15 | $1,577.23 | $1,576.29 | -0.060% | DOWN |
| 12-27 05:45–06:00 | $1,577.93 | $1,577.23 | -0.044% | DOWN |
| 12-27 05:30–05:45 | $1,577.03 | $1,577.93 | +0.057% | UP |

Updated 2026-12-27 07:33 UTC. Data: `data/kalshi/windows15.csv`.
