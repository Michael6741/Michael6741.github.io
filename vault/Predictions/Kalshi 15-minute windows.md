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

- Windows on record: 814 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 331 up / 341 down (49% up)
- Typical move last 24h: ±0.292%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-23 10:15–10:30 | $47,296.97 | $47,203.56 | -0.198% | DOWN |
| 12-23 10:00–10:15 | $47,110.60 | $47,296.97 | +0.396% | UP |
| 12-23 09:45–10:00 | $47,142.25 | $47,110.60 | -0.067% | DOWN |
| 12-23 09:30–09:45 | $47,107.81 | $47,142.25 | +0.073% | UP |
| 12-23 09:15–09:30 | $47,356.10 | $47,107.81 | -0.524% | DOWN |
| 12-23 09:00–09:15 | $47,250.37 | $47,356.10 | +0.224% | UP |
| 12-23 08:45–09:00 | $47,200.84 | $47,250.37 | +0.105% | UP |
| 12-23 08:30–08:45 | $47,236.59 | $47,200.84 | -0.076% | DOWN |

## ETH

- Windows on record: 814 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 356 up / 316 down (53% up)
- Typical move last 24h: ±0.283%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-23 10:15–10:30 | $1,519.72 | $1,517.23 | -0.164% | DOWN |
| 12-23 10:00–10:15 | $1,518.63 | $1,519.72 | +0.072% | UP |
| 12-23 09:45–10:00 | $1,518.63 | $1,518.63 | +0.000% | UP |
| 12-23 09:30–09:45 | $1,518.07 | $1,518.63 | +0.037% | UP |
| 12-23 09:15–09:30 | $1,523.32 | $1,518.07 | -0.345% | DOWN |
| 12-23 09:00–09:15 | $1,520.26 | $1,523.32 | +0.201% | UP |
| 12-23 08:45–09:00 | $1,519.62 | $1,520.26 | +0.042% | UP |
| 12-23 08:30–08:45 | $1,520.89 | $1,519.62 | -0.084% | DOWN |

Updated 2026-12-23 10:34 UTC. Data: `data/kalshi/windows15.csv`.
