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

- Windows on record: 154 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 45 up (YES) / 51 down (NO)
- Last 7 days: 69 up / 85 down (45% up)
- Typical move last 24h: ±0.289%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-16 11:15–11:30 | $43,766.29 | $43,985.61 | +0.501% | UP |
| 12-16 11:00–11:15 | $43,661.23 | $43,766.29 | +0.241% | UP |
| 12-16 10:45–11:00 | $43,614.24 | $43,661.23 | +0.108% | UP |
| 12-16 10:30–10:45 | $43,740.44 | $43,614.24 | -0.288% | DOWN |
| 12-16 10:15–10:30 | $44,030.02 | $43,740.44 | -0.658% | DOWN |
| 12-16 10:00–10:15 | $43,767.44 | $44,030.02 | +0.600% | UP |
| 12-16 09:45–10:00 | $43,813.79 | $43,767.44 | -0.106% | DOWN |
| 12-16 09:30–09:45 | $43,694.57 | $43,813.79 | +0.273% | UP |

## ETH

- Windows on record: 154 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 74 up / 80 down (48% up)
- Typical move last 24h: ±0.280%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-16 11:15–11:30 | $1,370.36 | $1,377.66 | +0.533% | UP |
| 12-16 11:00–11:15 | $1,366.15 | $1,370.36 | +0.308% | UP |
| 12-16 10:45–11:00 | $1,363.40 | $1,366.15 | +0.202% | UP |
| 12-16 10:30–10:45 | $1,366.72 | $1,363.40 | -0.243% | DOWN |
| 12-16 10:15–10:30 | $1,372.50 | $1,366.72 | -0.421% | DOWN |
| 12-16 10:00–10:15 | $1,366.92 | $1,372.50 | +0.408% | UP |
| 12-16 09:45–10:00 | $1,365.12 | $1,366.92 | +0.132% | UP |
| 12-16 09:30–09:45 | $1,359.76 | $1,365.12 | +0.394% | UP |

Updated 2026-12-16 11:34 UTC. Data: `data/kalshi/windows15.csv`.
