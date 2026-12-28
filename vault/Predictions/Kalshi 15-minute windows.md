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

- Windows on record: 1248 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 349 up / 323 down (52% up)
- Typical move last 24h: ±0.163%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-28 00:45–01:00 | $49,081.50 | $49,186.22 | +0.213% | UP |
| 12-28 00:30–00:45 | $49,167.24 | $49,081.50 | -0.174% | DOWN |
| 12-28 00:15–00:30 | $49,031.69 | $49,167.24 | +0.277% | UP |
| 12-28 00:00–00:15 | $49,232.26 | $49,031.69 | -0.407% | DOWN |
| 12-27 23:45–00:00 | $49,141.80 | $49,232.26 | +0.184% | UP |
| 12-27 23:30–23:45 | $49,097.17 | $49,141.80 | +0.091% | UP |
| 12-27 23:15–23:30 | $49,180.96 | $49,097.17 | -0.170% | DOWN |
| 12-27 23:00–23:15 | $49,544.61 | $49,180.96 | -0.734% | DOWN |

## ETH

- Windows on record: 1249 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 54 up (YES) / 42 down (NO)
- Last 7 days: 360 up / 312 down (54% up)
- Typical move last 24h: ±0.168%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-28 01:00–01:15 | $1,575.20 | $1,575.50 | +0.019% | UP |
| 12-28 00:45–01:00 | $1,573.03 | $1,575.20 | +0.138% | UP |
| 12-28 00:30–00:45 | $1,576.54 | $1,573.03 | -0.223% | DOWN |
| 12-28 00:15–00:30 | $1,572.65 | $1,576.54 | +0.247% | UP |
| 12-28 00:00–00:15 | $1,577.16 | $1,572.65 | -0.286% | DOWN |
| 12-27 23:45–00:00 | $1,573.31 | $1,577.16 | +0.245% | UP |
| 12-27 23:30–23:45 | $1,572.68 | $1,573.31 | +0.040% | UP |
| 12-27 23:15–23:30 | $1,574.85 | $1,572.68 | -0.138% | DOWN |

Updated 2026-12-28 01:15 UTC. Data: `data/kalshi/windows15.csv`.
