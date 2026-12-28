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

- Windows on record: 1330 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 354 up / 318 down (53% up)
- Typical move last 24h: ±0.192%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-28 21:15–21:30 | $48,610.96 | $48,777.16 | +0.342% | UP |
| 12-28 21:00–21:15 | $48,609.18 | $48,610.96 | +0.004% | UP |
| 12-28 20:45–21:00 | $48,573.15 | $48,609.18 | +0.074% | UP |
| 12-28 20:30–20:45 | $48,694.16 | $48,573.15 | -0.248% | DOWN |
| 12-28 20:15–20:30 | $48,651.29 | $48,694.16 | +0.088% | UP |
| 12-28 20:00–20:15 | $48,541.78 | $48,651.29 | +0.226% | UP |
| 12-28 19:45–20:00 | $48,491.07 | $48,541.78 | +0.105% | UP |
| 12-28 19:30–19:45 | $48,481.52 | $48,491.07 | +0.020% | UP |

## ETH

- Windows on record: 1330 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 361 up / 311 down (54% up)
- Typical move last 24h: ±0.197%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-28 21:15–21:30 | $1,556.43 | $1,561.91 | +0.352% | UP |
| 12-28 21:00–21:15 | $1,553.27 | $1,556.43 | +0.203% | UP |
| 12-28 20:45–21:00 | $1,551.54 | $1,553.27 | +0.112% | UP |
| 12-28 20:30–20:45 | $1,554.57 | $1,551.54 | -0.195% | DOWN |
| 12-28 20:15–20:30 | $1,552.02 | $1,554.57 | +0.164% | UP |
| 12-28 20:00–20:15 | $1,548.20 | $1,552.02 | +0.247% | UP |
| 12-28 19:45–20:00 | $1,546.84 | $1,548.20 | +0.088% | UP |
| 12-28 19:30–19:45 | $1,544.89 | $1,546.84 | +0.126% | UP |

Updated 2026-12-28 21:33 UTC. Data: `data/kalshi/windows15.csv`.
