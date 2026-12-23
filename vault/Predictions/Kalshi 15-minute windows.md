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

- Windows on record: 841 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 52 up (YES) / 44 down (NO)
- Last 7 days: 336 up / 336 down (50% up)
- Typical move last 24h: ±0.283%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-23 17:00–17:15 | $46,708.93 | $46,789.66 | +0.173% | UP |
| 12-23 16:45–17:00 | $46,757.10 | $46,708.93 | -0.103% | DOWN |
| 12-23 16:30–16:45 | $46,788.11 | $46,757.10 | -0.066% | DOWN |
| 12-23 16:15–16:30 | $46,639.84 | $46,788.11 | +0.318% | UP |
| 12-23 16:00–16:15 | $46,590.15 | $46,639.84 | +0.107% | UP |
| 12-23 15:45–16:00 | $46,339.63 | $46,590.15 | +0.541% | UP |
| 12-23 15:30–15:45 | $46,292.05 | $46,339.63 | +0.103% | UP |
| 12-23 15:15–15:30 | $46,440.97 | $46,292.05 | -0.321% | DOWN |

## ETH

- Windows on record: 841 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 53 up (YES) / 43 down (NO)
- Last 7 days: 356 up / 316 down (53% up)
- Typical move last 24h: ±0.281%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-23 17:00–17:15 | $1,500.94 | $1,503.84 | +0.193% | UP |
| 12-23 16:45–17:00 | $1,502.81 | $1,500.94 | -0.124% | DOWN |
| 12-23 16:30–16:45 | $1,501.47 | $1,502.81 | +0.089% | UP |
| 12-23 16:15–16:30 | $1,498.20 | $1,501.47 | +0.218% | UP |
| 12-23 16:00–16:15 | $1,498.52 | $1,498.20 | -0.021% | DOWN |
| 12-23 15:45–16:00 | $1,490.20 | $1,498.52 | +0.558% | UP |
| 12-23 15:30–15:45 | $1,490.15 | $1,490.20 | +0.003% | UP |
| 12-23 15:15–15:30 | $1,495.29 | $1,490.15 | -0.344% | DOWN |

Updated 2026-12-23 17:25 UTC. Data: `data/kalshi/windows15.csv`.
