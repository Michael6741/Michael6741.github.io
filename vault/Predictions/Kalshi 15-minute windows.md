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

- Windows on record: 790 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 330 up / 342 down (49% up)
- Typical move last 24h: ±0.307%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-23 04:15–04:30 | $47,010.62 | $47,118.71 | +0.230% | UP |
| 12-23 04:00–04:15 | $46,979.80 | $47,010.62 | +0.066% | UP |
| 12-23 03:45–04:00 | $46,980.47 | $46,979.80 | -0.001% | DOWN |
| 12-23 03:30–03:45 | $46,962.13 | $46,980.47 | +0.039% | UP |
| 12-23 03:15–03:30 | $47,178.74 | $46,962.13 | -0.459% | DOWN |
| 12-23 03:00–03:15 | $47,320.51 | $47,178.74 | -0.300% | DOWN |
| 12-23 02:45–03:00 | $46,969.12 | $47,320.51 | +0.748% | UP |
| 12-23 02:30–02:45 | $46,741.94 | $46,969.12 | +0.486% | UP |

## ETH

- Windows on record: 790 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 52 up (YES) / 44 down (NO)
- Last 7 days: 355 up / 317 down (53% up)
- Typical move last 24h: ±0.323%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-23 04:15–04:30 | $1,517.73 | $1,522.25 | +0.298% | UP |
| 12-23 04:00–04:15 | $1,516.22 | $1,517.73 | +0.100% | UP |
| 12-23 03:45–04:00 | $1,515.00 | $1,516.22 | +0.081% | UP |
| 12-23 03:30–03:45 | $1,513.96 | $1,515.00 | +0.069% | UP |
| 12-23 03:15–03:30 | $1,520.62 | $1,513.96 | -0.438% | DOWN |
| 12-23 03:00–03:15 | $1,526.68 | $1,520.62 | -0.397% | DOWN |
| 12-23 02:45–03:00 | $1,512.61 | $1,526.68 | +0.930% | UP |
| 12-23 02:30–02:45 | $1,506.90 | $1,512.61 | +0.379% | UP |

Updated 2026-12-23 04:33 UTC. Data: `data/kalshi/windows15.csv`.
