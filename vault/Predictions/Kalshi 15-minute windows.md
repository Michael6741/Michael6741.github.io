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

- Windows on record: 1510 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 342 up / 330 down (51% up)
- Typical move last 24h: ±0.176%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-30 18:15–18:30 | $48,159.83 | $48,391.82 | +0.482% | UP |
| 12-30 18:00–18:15 | $48,356.37 | $48,159.83 | -0.406% | DOWN |
| 12-30 17:45–18:00 | $48,526.70 | $48,356.37 | -0.351% | DOWN |
| 12-30 17:30–17:45 | $48,620.71 | $48,526.70 | -0.193% | DOWN |
| 12-30 17:15–17:30 | $48,653.07 | $48,620.71 | -0.067% | DOWN |
| 12-30 17:00–17:15 | $48,642.17 | $48,653.07 | +0.022% | UP |
| 12-30 16:45–17:00 | $48,709.69 | $48,642.17 | -0.139% | DOWN |
| 12-30 16:30–16:45 | $48,800.90 | $48,709.69 | -0.187% | DOWN |

## ETH

- Windows on record: 1510 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 348 up / 324 down (52% up)
- Typical move last 24h: ±0.201%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-30 18:15–18:30 | $1,549.77 | $1,560.63 | +0.701% | UP |
| 12-30 18:00–18:15 | $1,556.47 | $1,549.77 | -0.430% | DOWN |
| 12-30 17:45–18:00 | $1,563.95 | $1,556.47 | -0.478% | DOWN |
| 12-30 17:30–17:45 | $1,566.77 | $1,563.95 | -0.180% | DOWN |
| 12-30 17:15–17:30 | $1,568.22 | $1,566.77 | -0.092% | DOWN |
| 12-30 17:00–17:15 | $1,569.77 | $1,568.22 | -0.099% | DOWN |
| 12-30 16:45–17:00 | $1,572.25 | $1,569.77 | -0.158% | DOWN |
| 12-30 16:30–16:45 | $1,575.20 | $1,572.25 | -0.187% | DOWN |

Updated 2026-12-30 18:33 UTC. Data: `data/kalshi/windows15.csv`.
