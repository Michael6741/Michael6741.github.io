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

- Windows on record: 906 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 335 up / 337 down (50% up)
- Typical move last 24h: ±0.154%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-24 11:15–11:30 | $48,192.98 | $48,191.35 | -0.003% | DOWN |
| 12-24 11:00–11:15 | $48,196.79 | $48,192.98 | -0.008% | DOWN |
| 12-24 10:45–11:00 | $48,279.30 | $48,196.79 | -0.171% | DOWN |
| 12-24 10:30–10:45 | $48,252.75 | $48,279.30 | +0.055% | UP |
| 12-24 10:15–10:30 | $48,229.34 | $48,252.75 | +0.049% | UP |
| 12-24 10:00–10:15 | $48,201.70 | $48,229.34 | +0.057% | UP |
| 12-24 07:45–08:00 | $47,753.20 | $47,760.14 | +0.015% | UP |
| 12-24 07:30–07:45 | $47,787.67 | $47,753.20 | -0.072% | DOWN |

## ETH

- Windows on record: 906 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 53 up (YES) / 43 down (NO)
- Last 7 days: 354 up / 318 down (53% up)
- Typical move last 24h: ±0.183%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-24 11:15–11:30 | $1,563.02 | $1,561.34 | -0.107% | DOWN |
| 12-24 11:00–11:15 | $1,566.62 | $1,563.02 | -0.230% | DOWN |
| 12-24 10:45–11:00 | $1,569.25 | $1,566.62 | -0.168% | DOWN |
| 12-24 10:30–10:45 | $1,568.12 | $1,569.25 | +0.072% | UP |
| 12-24 10:15–10:30 | $1,569.70 | $1,568.12 | -0.101% | DOWN |
| 12-24 10:00–10:15 | $1,571.60 | $1,569.70 | -0.121% | DOWN |
| 12-24 07:45–08:00 | $1,550.69 | $1,552.27 | +0.102% | UP |
| 12-24 07:30–07:45 | $1,549.86 | $1,550.69 | +0.054% | UP |

Updated 2026-12-24 11:33 UTC. Data: `data/kalshi/windows15.csv`.
