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

- Windows on record: 950 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 335 up / 337 down (50% up)
- Typical move last 24h: ±0.220%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-24 22:15–22:30 | $48,812.83 | $49,378.80 | +1.159% | UP |
| 12-24 22:00–22:15 | $48,571.54 | $48,812.83 | +0.497% | UP |
| 12-24 21:45–22:00 | $48,440.31 | $48,571.54 | +0.271% | UP |
| 12-24 21:30–21:45 | $48,481.87 | $48,440.31 | -0.086% | DOWN |
| 12-24 21:15–21:30 | $48,517.39 | $48,481.87 | -0.073% | DOWN |
| 12-24 21:00–21:15 | $48,551.76 | $48,517.39 | -0.071% | DOWN |
| 12-24 20:45–21:00 | $48,400.29 | $48,551.76 | +0.313% | UP |
| 12-24 20:30–20:45 | $48,341.68 | $48,400.29 | +0.121% | UP |

## ETH

- Windows on record: 950 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 52 up (YES) / 44 down (NO)
- Last 7 days: 350 up / 322 down (52% up)
- Typical move last 24h: ±0.229%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-24 22:15–22:30 | $1,555.94 | $1,564.99 | +0.582% | UP |
| 12-24 22:00–22:15 | $1,547.77 | $1,555.94 | +0.528% | UP |
| 12-24 21:45–22:00 | $1,545.54 | $1,547.77 | +0.144% | UP |
| 12-24 21:30–21:45 | $1,546.16 | $1,545.54 | -0.040% | DOWN |
| 12-24 21:15–21:30 | $1,546.47 | $1,546.16 | -0.020% | DOWN |
| 12-24 21:00–21:15 | $1,544.79 | $1,546.47 | +0.109% | UP |
| 12-24 20:45–21:00 | $1,542.01 | $1,544.79 | +0.180% | UP |
| 12-24 20:30–20:45 | $1,537.87 | $1,542.01 | +0.269% | UP |

Updated 2026-12-24 22:33 UTC. Data: `data/kalshi/windows15.csv`.
