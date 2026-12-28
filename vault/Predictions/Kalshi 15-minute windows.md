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

- Windows on record: 1258 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 348 up / 324 down (52% up)
- Typical move last 24h: ±0.173%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-28 03:15–03:30 | $48,493.20 | $48,498.37 | +0.011% | UP |
| 12-28 03:00–03:15 | $48,469.63 | $48,493.20 | +0.049% | UP |
| 12-28 02:45–03:00 | $48,628.58 | $48,469.63 | -0.327% | DOWN |
| 12-28 02:30–02:45 | $48,716.71 | $48,628.58 | -0.181% | DOWN |
| 12-28 02:15–02:30 | $48,685.45 | $48,716.71 | +0.064% | UP |
| 12-28 02:00–02:15 | $48,777.95 | $48,685.45 | -0.190% | DOWN |
| 12-28 01:45–02:00 | $48,932.04 | $48,777.95 | -0.315% | DOWN |
| 12-28 01:30–01:45 | $48,979.39 | $48,932.04 | -0.097% | DOWN |

## ETH

- Windows on record: 1258 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 357 up / 315 down (53% up)
- Typical move last 24h: ±0.173%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-28 03:15–03:30 | $1,558.50 | $1,558.48 | -0.001% | DOWN |
| 12-28 03:00–03:15 | $1,557.37 | $1,558.50 | +0.073% | UP |
| 12-28 02:45–03:00 | $1,560.07 | $1,557.37 | -0.173% | DOWN |
| 12-28 02:30–02:45 | $1,563.41 | $1,560.07 | -0.214% | DOWN |
| 12-28 02:15–02:30 | $1,563.62 | $1,563.41 | -0.013% | DOWN |
| 12-28 02:00–02:15 | $1,563.73 | $1,563.62 | -0.007% | DOWN |
| 12-28 01:45–02:00 | $1,567.03 | $1,563.73 | -0.211% | DOWN |
| 12-28 01:30–01:45 | $1,569.33 | $1,567.03 | -0.147% | DOWN |

Updated 2026-12-28 03:33 UTC. Data: `data/kalshi/windows15.csv`.
