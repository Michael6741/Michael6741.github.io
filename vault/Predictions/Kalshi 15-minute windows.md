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

- Windows on record: 1298 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 45 up (YES) / 51 down (NO)
- Last 7 days: 351 up / 321 down (52% up)
- Typical move last 24h: ±0.198%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-28 13:15–13:30 | $48,296.73 | $48,509.03 | +0.440% | UP |
| 12-28 13:00–13:15 | $48,269.15 | $48,296.73 | +0.057% | UP |
| 12-28 12:45–13:00 | $48,295.39 | $48,269.15 | -0.054% | DOWN |
| 12-28 12:30–12:45 | $48,128.87 | $48,295.39 | +0.346% | UP |
| 12-28 12:15–12:30 | $48,157.09 | $48,128.87 | -0.059% | DOWN |
| 12-28 12:00–12:15 | $48,110.93 | $48,157.09 | +0.096% | UP |
| 12-28 11:45–12:00 | $48,249.18 | $48,110.93 | -0.286% | DOWN |
| 12-28 11:30–11:45 | $48,283.79 | $48,249.18 | -0.072% | DOWN |

## ETH

- Windows on record: 1298 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 47 up (YES) / 49 down (NO)
- Last 7 days: 358 up / 314 down (53% up)
- Typical move last 24h: ±0.204%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-28 13:15–13:30 | $1,536.21 | $1,538.70 | +0.162% | UP |
| 12-28 13:00–13:15 | $1,533.81 | $1,536.21 | +0.157% | UP |
| 12-28 12:45–13:00 | $1,534.43 | $1,533.81 | -0.040% | DOWN |
| 12-28 12:30–12:45 | $1,530.04 | $1,534.43 | +0.287% | UP |
| 12-28 12:15–12:30 | $1,531.88 | $1,530.04 | -0.120% | DOWN |
| 12-28 12:00–12:15 | $1,527.79 | $1,531.88 | +0.268% | UP |
| 12-28 11:45–12:00 | $1,535.18 | $1,527.79 | -0.481% | DOWN |
| 12-28 11:30–11:45 | $1,535.98 | $1,535.18 | -0.052% | DOWN |

Updated 2026-12-28 13:34 UTC. Data: `data/kalshi/windows15.csv`.
