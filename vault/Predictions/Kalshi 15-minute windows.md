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

- Windows on record: 1086 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 53 up (YES) / 43 down (NO)
- Last 7 days: 350 up / 322 down (52% up)
- Typical move last 24h: ±0.189%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-26 08:15–08:30 | $49,209.47 | $49,111.03 | -0.200% | DOWN |
| 12-26 08:00–08:15 | $49,199.86 | $49,209.47 | +0.019% | UP |
| 12-26 07:45–08:00 | $48,997.56 | $49,199.86 | +0.413% | UP |
| 12-26 07:30–07:45 | $48,975.14 | $48,997.56 | +0.046% | UP |
| 12-26 07:15–07:30 | $48,954.73 | $48,975.14 | +0.042% | UP |
| 12-26 07:00–07:15 | $48,922.46 | $48,954.73 | +0.066% | UP |
| 12-26 06:45–07:00 | $48,918.58 | $48,922.46 | +0.008% | UP |
| 12-26 06:30–06:45 | $48,928.50 | $48,918.58 | -0.020% | DOWN |

## ETH

- Windows on record: 1086 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 357 up / 315 down (53% up)
- Typical move last 24h: ±0.221%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-26 08:15–08:30 | $1,568.36 | $1,566.10 | -0.144% | DOWN |
| 12-26 08:00–08:15 | $1,566.71 | $1,568.36 | +0.105% | UP |
| 12-26 07:45–08:00 | $1,559.62 | $1,566.71 | +0.455% | UP |
| 12-26 07:30–07:45 | $1,558.74 | $1,559.62 | +0.057% | UP |
| 12-26 07:15–07:30 | $1,559.08 | $1,558.74 | -0.022% | DOWN |
| 12-26 07:00–07:15 | $1,557.50 | $1,559.08 | +0.101% | UP |
| 12-26 06:45–07:00 | $1,556.93 | $1,557.50 | +0.037% | UP |
| 12-26 06:30–06:45 | $1,557.73 | $1,556.93 | -0.051% | DOWN |

Updated 2026-12-26 08:33 UTC. Data: `data/kalshi/windows15.csv`.
