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

- Windows on record: 1466 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 349 up / 323 down (52% up)
- Typical move last 24h: ±0.177%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-30 07:15–07:30 | $48,573.12 | $48,479.21 | -0.193% | DOWN |
| 12-30 07:00–07:15 | $48,613.45 | $48,573.12 | -0.083% | DOWN |
| 12-30 06:45–07:00 | $48,564.21 | $48,613.45 | +0.101% | UP |
| 12-30 06:30–06:45 | $48,707.05 | $48,564.21 | -0.293% | DOWN |
| 12-30 06:15–06:30 | $48,656.60 | $48,707.05 | +0.104% | UP |
| 12-30 06:00–06:15 | $48,623.32 | $48,656.60 | +0.068% | UP |
| 12-30 05:45–06:00 | $48,604.97 | $48,623.32 | +0.038% | UP |
| 12-30 05:30–05:45 | $48,645.96 | $48,604.97 | -0.084% | DOWN |

## ETH

- Windows on record: 1466 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 47 up (YES) / 49 down (NO)
- Last 7 days: 352 up / 320 down (52% up)
- Typical move last 24h: ±0.187%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-30 07:15–07:30 | $1,568.90 | $1,566.25 | -0.169% | DOWN |
| 12-30 07:00–07:15 | $1,570.39 | $1,568.90 | -0.095% | DOWN |
| 12-30 06:45–07:00 | $1,570.45 | $1,570.39 | -0.004% | DOWN |
| 12-30 06:30–06:45 | $1,577.91 | $1,570.45 | -0.473% | DOWN |
| 12-30 06:15–06:30 | $1,575.08 | $1,577.91 | +0.180% | UP |
| 12-30 06:00–06:15 | $1,573.67 | $1,575.08 | +0.090% | UP |
| 12-30 05:45–06:00 | $1,571.41 | $1,573.67 | +0.144% | UP |
| 12-30 05:30–05:45 | $1,574.50 | $1,571.41 | -0.196% | DOWN |

Updated 2026-12-30 07:33 UTC. Data: `data/kalshi/windows15.csv`.
