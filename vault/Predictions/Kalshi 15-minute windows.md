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

- Windows on record: 986 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 54 up (YES) / 42 down (NO)
- Last 7 days: 342 up / 330 down (51% up)
- Typical move last 24h: ±0.241%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-25 07:15–07:30 | $49,754.55 | $49,457.37 | -0.597% | DOWN |
| 12-25 07:00–07:15 | $49,709.18 | $49,754.55 | +0.091% | UP |
| 12-25 06:45–07:00 | $49,664.46 | $49,709.18 | +0.090% | UP |
| 12-25 06:30–06:45 | $49,725.79 | $49,664.46 | -0.123% | DOWN |
| 12-25 06:15–06:30 | $49,699.92 | $49,725.79 | +0.052% | UP |
| 12-25 06:00–06:15 | $49,632.87 | $49,699.92 | +0.135% | UP |
| 12-25 05:45–06:00 | $49,719.12 | $49,632.87 | -0.173% | DOWN |
| 12-25 05:30–05:45 | $49,681.95 | $49,719.12 | +0.075% | UP |

## ETH

- Windows on record: 986 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 53 up (YES) / 43 down (NO)
- Last 7 days: 357 up / 315 down (53% up)
- Typical move last 24h: ±0.215%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-25 07:15–07:30 | $1,574.35 | $1,566.78 | -0.481% | DOWN |
| 12-25 07:00–07:15 | $1,572.23 | $1,574.35 | +0.135% | UP |
| 12-25 06:45–07:00 | $1,571.73 | $1,572.23 | +0.032% | UP |
| 12-25 06:30–06:45 | $1,573.46 | $1,571.73 | -0.110% | DOWN |
| 12-25 06:15–06:30 | $1,572.49 | $1,573.46 | +0.062% | UP |
| 12-25 06:00–06:15 | $1,572.06 | $1,572.49 | +0.027% | UP |
| 12-25 05:45–06:00 | $1,574.32 | $1,572.06 | -0.144% | DOWN |
| 12-25 05:30–05:45 | $1,571.45 | $1,574.32 | +0.183% | UP |

Updated 2026-12-25 07:34 UTC. Data: `data/kalshi/windows15.csv`.
