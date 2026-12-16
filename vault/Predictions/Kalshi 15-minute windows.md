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

- Windows on record: 150 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 44 up (YES) / 52 down (NO)
- Last 7 days: 66 up / 84 down (44% up)
- Typical move last 24h: ±0.282%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-16 10:15–10:30 | $44,030.02 | $43,740.44 | -0.658% | DOWN |
| 12-16 10:00–10:15 | $43,767.44 | $44,030.02 | +0.600% | UP |
| 12-16 09:45–10:00 | $43,813.79 | $43,767.44 | -0.106% | DOWN |
| 12-16 09:30–09:45 | $43,694.57 | $43,813.79 | +0.273% | UP |
| 12-16 09:15–09:30 | $44,143.12 | $43,694.57 | -1.016% | DOWN |
| 12-16 09:00–09:15 | $44,233.13 | $44,143.12 | -0.203% | DOWN |
| 12-16 08:45–09:00 | $44,383.43 | $44,233.13 | -0.339% | DOWN |
| 12-16 08:30–08:45 | $44,495.15 | $44,383.43 | -0.251% | DOWN |

## ETH

- Windows on record: 150 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 46 up (YES) / 50 down (NO)
- Last 7 days: 71 up / 79 down (47% up)
- Typical move last 24h: ±0.270%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-16 10:15–10:30 | $1,372.50 | $1,366.72 | -0.421% | DOWN |
| 12-16 10:00–10:15 | $1,366.92 | $1,372.50 | +0.408% | UP |
| 12-16 09:45–10:00 | $1,365.12 | $1,366.92 | +0.132% | UP |
| 12-16 09:30–09:45 | $1,359.76 | $1,365.12 | +0.394% | UP |
| 12-16 09:15–09:30 | $1,377.97 | $1,359.76 | -1.321% | DOWN |
| 12-16 09:00–09:15 | $1,377.85 | $1,377.97 | +0.009% | UP |
| 12-16 08:45–09:00 | $1,383.01 | $1,377.85 | -0.373% | DOWN |
| 12-16 08:30–08:45 | $1,385.40 | $1,383.01 | -0.172% | DOWN |

Updated 2026-12-16 10:33 UTC. Data: `data/kalshi/windows15.csv`.
