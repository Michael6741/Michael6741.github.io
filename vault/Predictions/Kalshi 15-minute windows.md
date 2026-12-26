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

- Windows on record: 1090 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 52 up (YES) / 44 down (NO)
- Last 7 days: 349 up / 323 down (52% up)
- Typical move last 24h: ±0.184%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-26 09:15–09:30 | $49,146.20 | $49,065.41 | -0.164% | DOWN |
| 12-26 09:00–09:15 | $49,093.05 | $49,146.20 | +0.108% | UP |
| 12-26 08:45–09:00 | $49,066.68 | $49,093.05 | +0.054% | UP |
| 12-26 08:30–08:45 | $49,111.03 | $49,066.68 | -0.090% | DOWN |
| 12-26 08:15–08:30 | $49,209.47 | $49,111.03 | -0.200% | DOWN |
| 12-26 08:00–08:15 | $49,199.86 | $49,209.47 | +0.019% | UP |
| 12-26 07:45–08:00 | $48,997.56 | $49,199.86 | +0.413% | UP |
| 12-26 07:30–07:45 | $48,975.14 | $48,997.56 | +0.046% | UP |

## ETH

- Windows on record: 1090 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 357 up / 315 down (53% up)
- Typical move last 24h: ±0.213%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-26 09:15–09:30 | $1,568.42 | $1,567.07 | -0.086% | DOWN |
| 12-26 09:00–09:15 | $1,566.68 | $1,568.42 | +0.111% | UP |
| 12-26 08:45–09:00 | $1,565.36 | $1,566.68 | +0.084% | UP |
| 12-26 08:30–08:45 | $1,566.10 | $1,565.36 | -0.047% | DOWN |
| 12-26 08:15–08:30 | $1,568.36 | $1,566.10 | -0.144% | DOWN |
| 12-26 08:00–08:15 | $1,566.71 | $1,568.36 | +0.105% | UP |
| 12-26 07:45–08:00 | $1,559.62 | $1,566.71 | +0.455% | UP |
| 12-26 07:30–07:45 | $1,558.74 | $1,559.62 | +0.057% | UP |

Updated 2026-12-26 09:33 UTC. Data: `data/kalshi/windows15.csv`.
