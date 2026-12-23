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

- Windows on record: 786 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 329 up / 343 down (49% up)
- Typical move last 24h: ±0.313%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-23 03:15–03:30 | $47,178.74 | $46,962.13 | -0.459% | DOWN |
| 12-23 03:00–03:15 | $47,320.51 | $47,178.74 | -0.300% | DOWN |
| 12-23 02:45–03:00 | $46,969.12 | $47,320.51 | +0.748% | UP |
| 12-23 02:30–02:45 | $46,741.94 | $46,969.12 | +0.486% | UP |
| 12-23 02:15–02:30 | $46,885.60 | $46,741.94 | -0.306% | DOWN |
| 12-23 02:00–02:15 | $47,170.86 | $46,885.60 | -0.605% | DOWN |
| 12-23 01:45–02:00 | $47,187.58 | $47,170.86 | -0.035% | DOWN |
| 12-23 01:30–01:45 | $47,283.20 | $47,187.58 | -0.202% | DOWN |

## ETH

- Windows on record: 786 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 353 up / 319 down (53% up)
- Typical move last 24h: ±0.324%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-23 03:15–03:30 | $1,520.62 | $1,513.96 | -0.438% | DOWN |
| 12-23 03:00–03:15 | $1,526.68 | $1,520.62 | -0.397% | DOWN |
| 12-23 02:45–03:00 | $1,512.61 | $1,526.68 | +0.930% | UP |
| 12-23 02:30–02:45 | $1,506.90 | $1,512.61 | +0.379% | UP |
| 12-23 02:15–02:30 | $1,511.33 | $1,506.90 | -0.293% | DOWN |
| 12-23 02:00–02:15 | $1,523.10 | $1,511.33 | -0.773% | DOWN |
| 12-23 01:45–02:00 | $1,520.08 | $1,523.10 | +0.199% | UP |
| 12-23 01:30–01:45 | $1,522.22 | $1,520.08 | -0.141% | DOWN |

Updated 2026-12-23 03:33 UTC. Data: `data/kalshi/windows15.csv`.
