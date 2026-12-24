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

- Windows on record: 954 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 336 up / 336 down (50% up)
- Typical move last 24h: ±0.224%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-24 23:15–23:30 | $49,131.50 | $49,106.94 | -0.050% | DOWN |
| 12-24 23:00–23:15 | $49,032.55 | $49,131.50 | +0.202% | UP |
| 12-24 22:45–23:00 | $48,916.99 | $49,032.55 | +0.236% | UP |
| 12-24 22:30–22:45 | $49,378.80 | $48,916.99 | -0.935% | DOWN |
| 12-24 22:15–22:30 | $48,812.83 | $49,378.80 | +1.159% | UP |
| 12-24 22:00–22:15 | $48,571.54 | $48,812.83 | +0.497% | UP |
| 12-24 21:45–22:00 | $48,440.31 | $48,571.54 | +0.271% | UP |
| 12-24 21:30–21:45 | $48,481.87 | $48,440.31 | -0.086% | DOWN |

## ETH

- Windows on record: 954 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 52 up (YES) / 44 down (NO)
- Last 7 days: 351 up / 321 down (52% up)
- Typical move last 24h: ±0.231%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-24 23:15–23:30 | $1,559.17 | $1,558.38 | -0.051% | DOWN |
| 12-24 23:00–23:15 | $1,556.28 | $1,559.17 | +0.186% | UP |
| 12-24 22:45–23:00 | $1,553.09 | $1,556.28 | +0.205% | UP |
| 12-24 22:30–22:45 | $1,564.99 | $1,553.09 | -0.760% | DOWN |
| 12-24 22:15–22:30 | $1,555.94 | $1,564.99 | +0.582% | UP |
| 12-24 22:00–22:15 | $1,547.77 | $1,555.94 | +0.528% | UP |
| 12-24 21:45–22:00 | $1,545.54 | $1,547.77 | +0.144% | UP |
| 12-24 21:30–21:45 | $1,546.16 | $1,545.54 | -0.040% | DOWN |

Updated 2026-12-24 23:30 UTC. Data: `data/kalshi/windows15.csv`.
