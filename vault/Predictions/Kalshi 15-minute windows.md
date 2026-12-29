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

- Windows on record: 1346 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 47 up (YES) / 49 down (NO)
- Last 7 days: 353 up / 319 down (53% up)
- Typical move last 24h: ±0.168%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-29 01:15–01:30 | $49,064.48 | $48,967.38 | -0.198% | DOWN |
| 12-29 01:00–01:15 | $48,888.54 | $49,064.48 | +0.360% | UP |
| 12-29 00:45–01:00 | $48,969.83 | $48,888.54 | -0.166% | DOWN |
| 12-29 00:30–00:45 | $48,932.98 | $48,969.83 | +0.075% | UP |
| 12-29 00:15–00:30 | $48,954.41 | $48,932.98 | -0.044% | DOWN |
| 12-29 00:00–00:15 | $48,965.89 | $48,954.41 | -0.023% | DOWN |
| 12-28 23:45–00:00 | $48,993.39 | $48,965.89 | -0.056% | DOWN |
| 12-28 23:30–23:45 | $48,796.73 | $48,993.39 | +0.403% | UP |

## ETH

- Windows on record: 1346 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 360 up / 312 down (54% up)
- Typical move last 24h: ±0.184%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-29 01:15–01:30 | $1,577.18 | $1,573.67 | -0.223% | DOWN |
| 12-29 01:00–01:15 | $1,568.24 | $1,577.18 | +0.570% | UP |
| 12-29 00:45–01:00 | $1,571.52 | $1,568.24 | -0.209% | DOWN |
| 12-29 00:30–00:45 | $1,571.77 | $1,571.52 | -0.016% | DOWN |
| 12-29 00:15–00:30 | $1,573.50 | $1,571.77 | -0.110% | DOWN |
| 12-29 00:00–00:15 | $1,573.39 | $1,573.50 | +0.007% | UP |
| 12-28 23:45–00:00 | $1,572.97 | $1,573.39 | +0.027% | UP |
| 12-28 23:30–23:45 | $1,563.86 | $1,572.97 | +0.583% | UP |

Updated 2026-12-29 01:33 UTC. Data: `data/kalshi/windows15.csv`.
