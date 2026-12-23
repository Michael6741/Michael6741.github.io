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

- Windows on record: 838 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 52 up (YES) / 44 down (NO)
- Last 7 days: 336 up / 336 down (50% up)
- Typical move last 24h: ±0.287%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-23 16:15–16:30 | $46,639.84 | $46,788.11 | +0.318% | UP |
| 12-23 16:00–16:15 | $46,590.15 | $46,639.84 | +0.107% | UP |
| 12-23 15:45–16:00 | $46,339.63 | $46,590.15 | +0.541% | UP |
| 12-23 15:30–15:45 | $46,292.05 | $46,339.63 | +0.103% | UP |
| 12-23 15:15–15:30 | $46,440.97 | $46,292.05 | -0.321% | DOWN |
| 12-23 15:00–15:15 | $46,529.61 | $46,440.97 | -0.191% | DOWN |
| 12-23 14:45–15:00 | $46,524.46 | $46,529.61 | +0.011% | UP |
| 12-23 14:30–14:45 | $46,688.78 | $46,524.46 | -0.352% | DOWN |

## ETH

- Windows on record: 838 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 52 up (YES) / 44 down (NO)
- Last 7 days: 355 up / 317 down (53% up)
- Typical move last 24h: ±0.282%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-23 16:15–16:30 | $1,498.20 | $1,501.47 | +0.218% | UP |
| 12-23 16:00–16:15 | $1,498.52 | $1,498.20 | -0.021% | DOWN |
| 12-23 15:45–16:00 | $1,490.20 | $1,498.52 | +0.558% | UP |
| 12-23 15:30–15:45 | $1,490.15 | $1,490.20 | +0.003% | UP |
| 12-23 15:15–15:30 | $1,495.29 | $1,490.15 | -0.344% | DOWN |
| 12-23 15:00–15:15 | $1,493.42 | $1,495.29 | +0.125% | UP |
| 12-23 14:45–15:00 | $1,492.30 | $1,493.42 | +0.075% | UP |
| 12-23 14:30–14:45 | $1,501.04 | $1,492.30 | -0.582% | DOWN |

Updated 2026-12-23 16:33 UTC. Data: `data/kalshi/windows15.csv`.
