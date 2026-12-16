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

- Windows on record: 182 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 42 up (YES) / 54 down (NO)
- Last 7 days: 79 up / 103 down (43% up)
- Typical move last 24h: ±0.277%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-16 18:15–18:30 | $42,581.95 | $42,684.41 | +0.241% | UP |
| 12-16 18:00–18:15 | $42,675.56 | $42,581.95 | -0.219% | DOWN |
| 12-16 17:45–18:00 | $42,892.75 | $42,675.56 | -0.506% | DOWN |
| 12-16 17:30–17:45 | $42,891.56 | $42,892.75 | +0.003% | UP |
| 12-16 17:15–17:30 | $42,913.35 | $42,891.56 | -0.051% | DOWN |
| 12-16 17:00–17:15 | $42,802.52 | $42,913.35 | +0.259% | UP |
| 12-16 16:45–17:00 | $42,717.28 | $42,802.52 | +0.200% | UP |
| 12-16 16:30–16:45 | $42,621.76 | $42,717.28 | +0.224% | UP |

## ETH

- Windows on record: 182 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 46 up (YES) / 50 down (NO)
- Last 7 days: 88 up / 94 down (48% up)
- Typical move last 24h: ±0.281%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-16 18:15–18:30 | $1,315.09 | $1,320.96 | +0.446% | UP |
| 12-16 18:00–18:15 | $1,314.75 | $1,315.09 | +0.026% | UP |
| 12-16 17:45–18:00 | $1,317.21 | $1,314.75 | -0.187% | DOWN |
| 12-16 17:30–17:45 | $1,315.16 | $1,317.21 | +0.156% | UP |
| 12-16 17:15–17:30 | $1,314.98 | $1,315.16 | +0.014% | UP |
| 12-16 17:00–17:15 | $1,310.65 | $1,314.98 | +0.330% | UP |
| 12-16 16:45–17:00 | $1,311.37 | $1,310.65 | -0.055% | DOWN |
| 12-16 16:30–16:45 | $1,309.27 | $1,311.37 | +0.160% | UP |

Updated 2026-12-16 18:34 UTC. Data: `data/kalshi/windows15.csv`.
