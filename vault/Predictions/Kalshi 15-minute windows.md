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

- Windows on record: 442 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 52 up (YES) / 44 down (NO)
- Last 7 days: 210 up / 232 down (48% up)
- Typical move last 24h: ±0.240%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-19 13:15–13:30 | $47,256.28 | $47,259.50 | +0.007% | UP |
| 12-19 13:00–13:15 | $47,157.70 | $47,256.28 | +0.209% | UP |
| 12-19 12:45–13:00 | $47,096.71 | $47,157.70 | +0.130% | UP |
| 12-19 12:30–12:45 | $47,077.67 | $47,096.71 | +0.040% | UP |
| 12-19 12:15–12:30 | $47,141.77 | $47,077.67 | -0.136% | DOWN |
| 12-19 12:00–12:15 | $47,190.39 | $47,141.77 | -0.103% | DOWN |
| 12-19 11:45–12:00 | $47,165.85 | $47,190.39 | +0.052% | UP |
| 12-19 11:30–11:45 | $47,221.33 | $47,165.85 | -0.117% | DOWN |

## ETH

- Windows on record: 442 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 225 up / 217 down (51% up)
- Typical move last 24h: ±0.296%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-19 13:15–13:30 | $1,562.99 | $1,559.80 | -0.204% | DOWN |
| 12-19 13:00–13:15 | $1,561.92 | $1,562.99 | +0.069% | UP |
| 12-19 12:45–13:00 | $1,558.42 | $1,561.92 | +0.225% | UP |
| 12-19 12:30–12:45 | $1,560.45 | $1,558.42 | -0.130% | DOWN |
| 12-19 12:15–12:30 | $1,562.04 | $1,560.45 | -0.102% | DOWN |
| 12-19 12:00–12:15 | $1,562.35 | $1,562.04 | -0.020% | DOWN |
| 12-19 11:45–12:00 | $1,565.98 | $1,562.35 | -0.232% | DOWN |
| 12-19 11:30–11:45 | $1,568.76 | $1,565.98 | -0.177% | DOWN |

Updated 2026-12-19 13:33 UTC. Data: `data/kalshi/windows15.csv`.
