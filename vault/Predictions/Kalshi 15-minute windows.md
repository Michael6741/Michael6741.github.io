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

- Windows on record: 982 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 55 up (YES) / 41 down (NO)
- Last 7 days: 340 up / 332 down (51% up)
- Typical move last 24h: ±0.237%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-25 06:15–06:30 | $49,699.92 | $49,725.79 | +0.052% | UP |
| 12-25 06:00–06:15 | $49,632.87 | $49,699.92 | +0.135% | UP |
| 12-25 05:45–06:00 | $49,719.12 | $49,632.87 | -0.173% | DOWN |
| 12-25 05:30–05:45 | $49,681.95 | $49,719.12 | +0.075% | UP |
| 12-25 05:15–05:30 | $49,526.77 | $49,681.95 | +0.313% | UP |
| 12-25 05:00–05:15 | $49,330.28 | $49,526.77 | +0.398% | UP |
| 12-25 04:45–05:00 | $49,313.36 | $49,330.28 | +0.034% | UP |
| 12-25 04:30–04:45 | $49,236.39 | $49,313.36 | +0.156% | UP |

## ETH

- Windows on record: 982 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 53 up (YES) / 43 down (NO)
- Last 7 days: 355 up / 317 down (53% up)
- Typical move last 24h: ±0.214%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-25 06:15–06:30 | $1,572.49 | $1,573.46 | +0.062% | UP |
| 12-25 06:00–06:15 | $1,572.06 | $1,572.49 | +0.027% | UP |
| 12-25 05:45–06:00 | $1,574.32 | $1,572.06 | -0.144% | DOWN |
| 12-25 05:30–05:45 | $1,571.45 | $1,574.32 | +0.183% | UP |
| 12-25 05:15–05:30 | $1,567.91 | $1,571.45 | +0.226% | UP |
| 12-25 05:00–05:15 | $1,563.49 | $1,567.91 | +0.283% | UP |
| 12-25 04:45–05:00 | $1,564.44 | $1,563.49 | -0.061% | DOWN |
| 12-25 04:30–04:45 | $1,563.10 | $1,564.44 | +0.086% | UP |

Updated 2026-12-25 06:34 UTC. Data: `data/kalshi/windows15.csv`.
