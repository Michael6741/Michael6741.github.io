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

- Windows on record: 866 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 335 up / 337 down (50% up)
- Typical move last 24h: ±0.196%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-23 23:15–23:30 | $47,035.01 | $47,015.35 | -0.042% | DOWN |
| 12-23 23:00–23:15 | $46,993.83 | $47,035.01 | +0.088% | UP |
| 12-23 22:45–23:00 | $47,036.78 | $46,993.83 | -0.091% | DOWN |
| 12-23 22:30–22:45 | $47,157.91 | $47,036.78 | -0.257% | DOWN |
| 12-23 22:15–22:30 | $47,190.89 | $47,157.91 | -0.070% | DOWN |
| 12-23 22:00–22:15 | $46,885.32 | $47,190.89 | +0.652% | UP |
| 12-23 21:45–22:00 | $46,867.38 | $46,885.32 | +0.038% | UP |
| 12-23 21:30–21:45 | $46,878.50 | $46,867.38 | -0.024% | DOWN |

## ETH

- Windows on record: 866 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 354 up / 318 down (53% up)
- Typical move last 24h: ±0.214%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-23 23:15–23:30 | $1,522.17 | $1,522.38 | +0.014% | UP |
| 12-23 23:00–23:15 | $1,517.16 | $1,522.17 | +0.330% | UP |
| 12-23 22:45–23:00 | $1,520.26 | $1,517.16 | -0.204% | DOWN |
| 12-23 22:30–22:45 | $1,526.80 | $1,520.26 | -0.428% | DOWN |
| 12-23 22:15–22:30 | $1,532.02 | $1,526.80 | -0.341% | DOWN |
| 12-23 22:00–22:15 | $1,516.09 | $1,532.02 | +1.051% | UP |
| 12-23 21:45–22:00 | $1,515.53 | $1,516.09 | +0.037% | UP |
| 12-23 21:30–21:45 | $1,515.04 | $1,515.53 | +0.032% | UP |

Updated 2026-12-23 23:33 UTC. Data: `data/kalshi/windows15.csv`.
