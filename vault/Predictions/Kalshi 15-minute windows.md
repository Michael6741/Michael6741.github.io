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

- Windows on record: 1582 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 47 up (YES) / 49 down (NO)
- Last 7 days: 342 up / 330 down (51% up)
- Typical move last 24h: ±0.257%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-31 14:15–14:30 | $50,949.47 | $50,702.97 | -0.484% | DOWN |
| 12-31 14:00–14:15 | $50,902.85 | $50,949.47 | +0.092% | UP |
| 12-31 13:45–14:00 | $50,809.76 | $50,902.85 | +0.183% | UP |
| 12-31 13:30–13:45 | $50,835.53 | $50,809.76 | -0.051% | DOWN |
| 12-31 13:15–13:30 | $50,889.67 | $50,835.53 | -0.106% | DOWN |
| 12-31 13:00–13:15 | $50,928.04 | $50,889.67 | -0.075% | DOWN |
| 12-31 12:45–13:00 | $50,970.99 | $50,928.04 | -0.084% | DOWN |
| 12-31 12:30–12:45 | $50,822.58 | $50,970.99 | +0.292% | UP |

## ETH

- Windows on record: 1582 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 349 up / 323 down (52% up)
- Typical move last 24h: ±0.253%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-31 14:15–14:30 | $1,643.70 | $1,640.02 | -0.224% | DOWN |
| 12-31 14:00–14:15 | $1,639.12 | $1,643.70 | +0.279% | UP |
| 12-31 13:45–14:00 | $1,634.64 | $1,639.12 | +0.274% | UP |
| 12-31 13:30–13:45 | $1,633.77 | $1,634.64 | +0.053% | UP |
| 12-31 13:15–13:30 | $1,635.06 | $1,633.77 | -0.079% | DOWN |
| 12-31 13:00–13:15 | $1,636.99 | $1,635.06 | -0.118% | DOWN |
| 12-31 12:45–13:00 | $1,638.50 | $1,636.99 | -0.092% | DOWN |
| 12-31 12:30–12:45 | $1,633.48 | $1,638.50 | +0.307% | UP |

Updated 2026-12-31 14:35 UTC. Data: `data/kalshi/windows15.csv`.
