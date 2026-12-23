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

- Windows on record: 782 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 330 up / 342 down (49% up)
- Typical move last 24h: ±0.307%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-23 02:15–02:30 | $46,885.60 | $46,741.94 | -0.306% | DOWN |
| 12-23 02:00–02:15 | $47,170.86 | $46,885.60 | -0.605% | DOWN |
| 12-23 01:45–02:00 | $47,187.58 | $47,170.86 | -0.035% | DOWN |
| 12-23 01:30–01:45 | $47,283.20 | $47,187.58 | -0.202% | DOWN |
| 12-23 01:15–01:30 | $47,348.61 | $47,283.20 | -0.138% | DOWN |
| 12-23 01:00–01:15 | $47,434.23 | $47,348.61 | -0.180% | DOWN |
| 12-23 00:45–01:00 | $47,570.25 | $47,434.23 | -0.286% | DOWN |
| 12-23 00:30–00:45 | $47,555.94 | $47,570.25 | +0.030% | UP |

## ETH

- Windows on record: 782 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 353 up / 319 down (53% up)
- Typical move last 24h: ±0.321%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-23 02:15–02:30 | $1,511.33 | $1,506.90 | -0.293% | DOWN |
| 12-23 02:00–02:15 | $1,523.10 | $1,511.33 | -0.773% | DOWN |
| 12-23 01:45–02:00 | $1,520.08 | $1,523.10 | +0.199% | UP |
| 12-23 01:30–01:45 | $1,522.22 | $1,520.08 | -0.141% | DOWN |
| 12-23 01:15–01:30 | $1,522.96 | $1,522.22 | -0.049% | DOWN |
| 12-23 01:00–01:15 | $1,527.14 | $1,522.96 | -0.274% | DOWN |
| 12-23 00:45–01:00 | $1,534.35 | $1,527.14 | -0.470% | DOWN |
| 12-23 00:30–00:45 | $1,532.59 | $1,534.35 | +0.115% | UP |

Updated 2026-12-23 02:31 UTC. Data: `data/kalshi/windows15.csv`.
