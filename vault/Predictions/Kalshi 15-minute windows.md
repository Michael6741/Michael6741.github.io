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

- Windows on record: 494 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 236 up / 258 down (48% up)
- Typical move last 24h: ±0.134%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-20 02:15–02:30 | $46,777.56 | $46,658.96 | -0.254% | DOWN |
| 12-20 02:00–02:15 | $46,959.58 | $46,777.56 | -0.388% | DOWN |
| 12-20 01:45–02:00 | $46,935.88 | $46,959.58 | +0.051% | UP |
| 12-20 01:30–01:45 | $46,914.56 | $46,935.88 | +0.045% | UP |
| 12-20 01:15–01:30 | $46,978.52 | $46,914.56 | -0.136% | DOWN |
| 12-20 01:00–01:15 | $46,940.86 | $46,978.52 | +0.080% | UP |
| 12-20 00:45–01:00 | $46,967.00 | $46,940.86 | -0.056% | DOWN |
| 12-20 00:30–00:45 | $46,860.85 | $46,967.00 | +0.227% | UP |

## ETH

- Windows on record: 494 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 253 up / 241 down (51% up)
- Typical move last 24h: ±0.187%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-20 02:15–02:30 | $1,557.86 | $1,550.76 | -0.456% | DOWN |
| 12-20 02:00–02:15 | $1,561.92 | $1,557.86 | -0.260% | DOWN |
| 12-20 01:45–02:00 | $1,563.07 | $1,561.92 | -0.074% | DOWN |
| 12-20 01:30–01:45 | $1,562.00 | $1,563.07 | +0.069% | UP |
| 12-20 01:15–01:30 | $1,564.32 | $1,562.00 | -0.148% | DOWN |
| 12-20 01:00–01:15 | $1,562.38 | $1,564.32 | +0.124% | UP |
| 12-20 00:45–01:00 | $1,564.07 | $1,562.38 | -0.108% | DOWN |
| 12-20 00:30–00:45 | $1,559.01 | $1,564.07 | +0.325% | UP |

Updated 2026-12-20 02:35 UTC. Data: `data/kalshi/windows15.csv`.
