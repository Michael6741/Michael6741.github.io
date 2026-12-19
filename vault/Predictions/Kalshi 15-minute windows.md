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

- Windows on record: 482 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 231 up / 251 down (48% up)
- Typical move last 24h: ±0.164%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-19 23:15–23:30 | $47,087.82 | $47,077.18 | -0.023% | DOWN |
| 12-19 23:00–23:15 | $47,136.79 | $47,087.82 | -0.104% | DOWN |
| 12-19 22:45–23:00 | $47,168.45 | $47,136.79 | -0.067% | DOWN |
| 12-19 22:30–22:45 | $47,108.01 | $47,168.45 | +0.128% | UP |
| 12-19 22:15–22:30 | $47,033.76 | $47,108.01 | +0.158% | UP |
| 12-19 22:00–22:15 | $47,178.54 | $47,033.76 | -0.307% | DOWN |
| 12-19 21:45–22:00 | $47,191.44 | $47,178.54 | -0.027% | DOWN |
| 12-19 21:30–21:45 | $47,154.30 | $47,191.44 | +0.079% | UP |

## ETH

- Windows on record: 482 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 52 up (YES) / 44 down (NO)
- Last 7 days: 248 up / 234 down (51% up)
- Typical move last 24h: ±0.212%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-19 23:15–23:30 | $1,560.84 | $1,562.12 | +0.082% | UP |
| 12-19 23:00–23:15 | $1,561.84 | $1,560.84 | -0.064% | DOWN |
| 12-19 22:45–23:00 | $1,561.63 | $1,561.84 | +0.013% | UP |
| 12-19 22:30–22:45 | $1,558.65 | $1,561.63 | +0.191% | UP |
| 12-19 22:15–22:30 | $1,555.78 | $1,558.65 | +0.184% | UP |
| 12-19 22:00–22:15 | $1,560.48 | $1,555.78 | -0.301% | DOWN |
| 12-19 21:45–22:00 | $1,561.14 | $1,560.48 | -0.042% | DOWN |
| 12-19 21:30–21:45 | $1,556.40 | $1,561.14 | +0.304% | UP |

Updated 2026-12-19 23:34 UTC. Data: `data/kalshi/windows15.csv`.
