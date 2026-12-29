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

- Windows on record: 1350 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 352 up / 320 down (52% up)
- Typical move last 24h: ±0.174%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-29 02:15–02:30 | $48,673.55 | $48,938.76 | +0.545% | UP |
| 12-29 02:00–02:15 | $48,947.03 | $48,673.55 | -0.559% | DOWN |
| 12-29 01:45–02:00 | $48,980.92 | $48,947.03 | -0.069% | DOWN |
| 12-29 01:30–01:45 | $48,967.38 | $48,980.92 | +0.028% | UP |
| 12-29 01:15–01:30 | $49,064.48 | $48,967.38 | -0.198% | DOWN |
| 12-29 01:00–01:15 | $48,888.54 | $49,064.48 | +0.360% | UP |
| 12-29 00:45–01:00 | $48,969.83 | $48,888.54 | -0.166% | DOWN |
| 12-29 00:30–00:45 | $48,932.98 | $48,969.83 | +0.075% | UP |

## ETH

- Windows on record: 1350 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 358 up / 314 down (53% up)
- Typical move last 24h: ±0.192%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-29 02:15–02:30 | $1,564.60 | $1,573.13 | +0.545% | UP |
| 12-29 02:00–02:15 | $1,572.16 | $1,564.60 | -0.481% | DOWN |
| 12-29 01:45–02:00 | $1,573.48 | $1,572.16 | -0.084% | DOWN |
| 12-29 01:30–01:45 | $1,573.67 | $1,573.48 | -0.012% | DOWN |
| 12-29 01:15–01:30 | $1,577.18 | $1,573.67 | -0.223% | DOWN |
| 12-29 01:00–01:15 | $1,568.24 | $1,577.18 | +0.570% | UP |
| 12-29 00:45–01:00 | $1,571.52 | $1,568.24 | -0.209% | DOWN |
| 12-29 00:30–00:45 | $1,571.77 | $1,571.52 | -0.016% | DOWN |

Updated 2026-12-29 02:35 UTC. Data: `data/kalshi/windows15.csv`.
