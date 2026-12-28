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

- Windows on record: 1334 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 47 up (YES) / 49 down (NO)
- Last 7 days: 354 up / 318 down (53% up)
- Typical move last 24h: ±0.186%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-28 22:15–22:30 | $48,633.94 | $48,559.43 | -0.153% | DOWN |
| 12-28 22:00–22:15 | $48,615.20 | $48,633.94 | +0.038% | UP |
| 12-28 21:45–22:00 | $48,714.79 | $48,615.20 | -0.204% | DOWN |
| 12-28 21:30–21:45 | $48,777.16 | $48,714.79 | -0.128% | DOWN |
| 12-28 21:15–21:30 | $48,610.96 | $48,777.16 | +0.342% | UP |
| 12-28 21:00–21:15 | $48,609.18 | $48,610.96 | +0.004% | UP |
| 12-28 20:45–21:00 | $48,573.15 | $48,609.18 | +0.074% | UP |
| 12-28 20:30–20:45 | $48,694.16 | $48,573.15 | -0.248% | DOWN |

## ETH

- Windows on record: 1334 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 47 up (YES) / 49 down (NO)
- Last 7 days: 360 up / 312 down (54% up)
- Typical move last 24h: ±0.193%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-28 22:15–22:30 | $1,557.50 | $1,554.89 | -0.168% | DOWN |
| 12-28 22:00–22:15 | $1,554.54 | $1,557.50 | +0.190% | UP |
| 12-28 21:45–22:00 | $1,559.91 | $1,554.54 | -0.344% | DOWN |
| 12-28 21:30–21:45 | $1,561.91 | $1,559.91 | -0.128% | DOWN |
| 12-28 21:15–21:30 | $1,556.43 | $1,561.91 | +0.352% | UP |
| 12-28 21:00–21:15 | $1,553.27 | $1,556.43 | +0.203% | UP |
| 12-28 20:45–21:00 | $1,551.54 | $1,553.27 | +0.112% | UP |
| 12-28 20:30–20:45 | $1,554.57 | $1,551.54 | -0.195% | DOWN |

Updated 2026-12-28 22:33 UTC. Data: `data/kalshi/windows15.csv`.
