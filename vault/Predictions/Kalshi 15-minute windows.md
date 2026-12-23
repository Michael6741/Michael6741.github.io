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

- Windows on record: 834 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 332 up / 340 down (49% up)
- Typical move last 24h: ±0.288%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-23 15:15–15:30 | $46,440.97 | $46,292.05 | -0.321% | DOWN |
| 12-23 15:00–15:15 | $46,529.61 | $46,440.97 | -0.191% | DOWN |
| 12-23 14:45–15:00 | $46,524.46 | $46,529.61 | +0.011% | UP |
| 12-23 14:30–14:45 | $46,688.78 | $46,524.46 | -0.352% | DOWN |
| 12-23 14:15–14:30 | $46,869.82 | $46,688.78 | -0.386% | DOWN |
| 12-23 14:00–14:15 | $46,832.56 | $46,869.82 | +0.080% | UP |
| 12-23 13:45–14:00 | $46,855.74 | $46,832.56 | -0.050% | DOWN |
| 12-23 13:30–13:45 | $47,247.93 | $46,855.74 | -0.830% | DOWN |

## ETH

- Windows on record: 834 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 52 up (YES) / 44 down (NO)
- Last 7 days: 353 up / 319 down (53% up)
- Typical move last 24h: ±0.289%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-23 15:15–15:30 | $1,495.29 | $1,490.15 | -0.344% | DOWN |
| 12-23 15:00–15:15 | $1,493.42 | $1,495.29 | +0.125% | UP |
| 12-23 14:45–15:00 | $1,492.30 | $1,493.42 | +0.075% | UP |
| 12-23 14:30–14:45 | $1,501.04 | $1,492.30 | -0.582% | DOWN |
| 12-23 14:15–14:30 | $1,509.03 | $1,501.04 | -0.529% | DOWN |
| 12-23 14:00–14:15 | $1,507.34 | $1,509.03 | +0.112% | UP |
| 12-23 13:45–14:00 | $1,505.46 | $1,507.34 | +0.125% | UP |
| 12-23 13:30–13:45 | $1,517.93 | $1,505.46 | -0.822% | DOWN |

Updated 2026-12-23 15:33 UTC. Data: `data/kalshi/windows15.csv`.
