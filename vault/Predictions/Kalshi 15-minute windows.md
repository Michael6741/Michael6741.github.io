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

- Windows on record: 810 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 332 up / 340 down (49% up)
- Typical move last 24h: ±0.291%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-23 09:15–09:30 | $47,356.10 | $47,107.81 | -0.524% | DOWN |
| 12-23 09:00–09:15 | $47,250.37 | $47,356.10 | +0.224% | UP |
| 12-23 08:45–09:00 | $47,200.84 | $47,250.37 | +0.105% | UP |
| 12-23 08:30–08:45 | $47,236.59 | $47,200.84 | -0.076% | DOWN |
| 12-23 08:15–08:30 | $47,273.35 | $47,236.59 | -0.078% | DOWN |
| 12-23 08:00–08:15 | $47,390.12 | $47,273.35 | -0.246% | DOWN |
| 12-23 07:45–08:00 | $47,310.00 | $47,390.12 | +0.169% | UP |
| 12-23 07:30–07:45 | $47,345.88 | $47,310.00 | -0.076% | DOWN |

## ETH

- Windows on record: 810 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 354 up / 318 down (53% up)
- Typical move last 24h: ±0.292%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-23 09:15–09:30 | $1,523.32 | $1,518.07 | -0.345% | DOWN |
| 12-23 09:00–09:15 | $1,520.26 | $1,523.32 | +0.201% | UP |
| 12-23 08:45–09:00 | $1,519.62 | $1,520.26 | +0.042% | UP |
| 12-23 08:30–08:45 | $1,520.89 | $1,519.62 | -0.084% | DOWN |
| 12-23 08:15–08:30 | $1,523.34 | $1,520.89 | -0.161% | DOWN |
| 12-23 08:00–08:15 | $1,526.90 | $1,523.34 | -0.233% | DOWN |
| 12-23 07:45–08:00 | $1,524.99 | $1,526.90 | +0.125% | UP |
| 12-23 07:30–07:45 | $1,526.24 | $1,524.99 | -0.082% | DOWN |

Updated 2026-12-23 09:33 UTC. Data: `data/kalshi/windows15.csv`.
