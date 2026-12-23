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

- Windows on record: 830 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 53 up (YES) / 43 down (NO)
- Last 7 days: 332 up / 340 down (49% up)
- Typical move last 24h: ±0.285%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-23 14:15–14:30 | $46,869.82 | $46,688.78 | -0.386% | DOWN |
| 12-23 14:00–14:15 | $46,832.56 | $46,869.82 | +0.080% | UP |
| 12-23 13:45–14:00 | $46,855.74 | $46,832.56 | -0.050% | DOWN |
| 12-23 13:30–13:45 | $47,247.93 | $46,855.74 | -0.830% | DOWN |
| 12-23 13:15–13:30 | $47,225.50 | $47,247.93 | +0.048% | UP |
| 12-23 13:00–13:15 | $47,192.49 | $47,225.50 | +0.070% | UP |
| 12-23 12:45–13:00 | $47,324.02 | $47,192.49 | -0.278% | DOWN |
| 12-23 12:30–12:45 | $47,336.13 | $47,324.02 | -0.026% | DOWN |

## ETH

- Windows on record: 830 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 354 up / 318 down (53% up)
- Typical move last 24h: ±0.282%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-23 14:15–14:30 | $1,509.03 | $1,501.04 | -0.529% | DOWN |
| 12-23 14:00–14:15 | $1,507.34 | $1,509.03 | +0.112% | UP |
| 12-23 13:45–14:00 | $1,505.46 | $1,507.34 | +0.125% | UP |
| 12-23 13:30–13:45 | $1,517.93 | $1,505.46 | -0.822% | DOWN |
| 12-23 13:15–13:30 | $1,520.02 | $1,517.93 | -0.138% | DOWN |
| 12-23 13:00–13:15 | $1,520.83 | $1,520.02 | -0.053% | DOWN |
| 12-23 12:45–13:00 | $1,523.37 | $1,520.83 | -0.167% | DOWN |
| 12-23 12:30–12:45 | $1,525.12 | $1,523.37 | -0.115% | DOWN |

Updated 2026-12-23 14:35 UTC. Data: `data/kalshi/windows15.csv`.
