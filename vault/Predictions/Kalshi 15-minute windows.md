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

- Windows on record: 970 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 52 up (YES) / 44 down (NO)
- Last 7 days: 336 up / 336 down (50% up)
- Typical move last 24h: ±0.230%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-25 03:15–03:30 | $49,226.53 | $49,220.94 | -0.011% | DOWN |
| 12-25 03:00–03:15 | $49,339.37 | $49,226.53 | -0.229% | DOWN |
| 12-25 02:45–03:00 | $49,464.63 | $49,339.37 | -0.253% | DOWN |
| 12-25 02:30–02:45 | $49,470.60 | $49,464.63 | -0.012% | DOWN |
| 12-25 02:15–02:30 | $49,450.34 | $49,470.60 | +0.041% | UP |
| 12-25 02:00–02:15 | $49,539.67 | $49,450.34 | -0.180% | DOWN |
| 12-25 01:45–02:00 | $49,418.26 | $49,539.67 | +0.246% | UP |
| 12-25 01:30–01:45 | $49,291.65 | $49,418.26 | +0.257% | UP |

## ETH

- Windows on record: 970 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 353 up / 319 down (53% up)
- Typical move last 24h: ±0.218%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-25 03:15–03:30 | $1,559.13 | $1,561.22 | +0.134% | UP |
| 12-25 03:00–03:15 | $1,562.41 | $1,559.13 | -0.210% | DOWN |
| 12-25 02:45–03:00 | $1,566.35 | $1,562.41 | -0.252% | DOWN |
| 12-25 02:30–02:45 | $1,567.22 | $1,566.35 | -0.056% | DOWN |
| 12-25 02:15–02:30 | $1,568.15 | $1,567.22 | -0.059% | DOWN |
| 12-25 02:00–02:15 | $1,569.13 | $1,568.15 | -0.062% | DOWN |
| 12-25 01:45–02:00 | $1,564.05 | $1,569.13 | +0.325% | UP |
| 12-25 01:30–01:45 | $1,561.16 | $1,564.05 | +0.185% | UP |

Updated 2026-12-25 03:34 UTC. Data: `data/kalshi/windows15.csv`.
