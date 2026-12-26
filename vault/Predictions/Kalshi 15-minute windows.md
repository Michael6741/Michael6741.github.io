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

- Windows on record: 1094 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 349 up / 323 down (52% up)
- Typical move last 24h: ±0.183%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-26 10:15–10:30 | $48,856.91 | $48,896.89 | +0.082% | UP |
| 12-26 10:00–10:15 | $48,796.10 | $48,856.91 | +0.125% | UP |
| 12-26 09:45–10:00 | $48,944.44 | $48,796.10 | -0.303% | DOWN |
| 12-26 09:30–09:45 | $49,065.41 | $48,944.44 | -0.246% | DOWN |
| 12-26 09:15–09:30 | $49,146.20 | $49,065.41 | -0.164% | DOWN |
| 12-26 09:00–09:15 | $49,093.05 | $49,146.20 | +0.108% | UP |
| 12-26 08:45–09:00 | $49,066.68 | $49,093.05 | +0.054% | UP |
| 12-26 08:30–08:45 | $49,111.03 | $49,066.68 | -0.090% | DOWN |

## ETH

- Windows on record: 1094 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 356 up / 316 down (53% up)
- Typical move last 24h: ±0.212%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-26 10:15–10:30 | $1,561.72 | $1,562.88 | +0.074% | UP |
| 12-26 10:00–10:15 | $1,558.40 | $1,561.72 | +0.213% | UP |
| 12-26 09:45–10:00 | $1,563.56 | $1,558.40 | -0.330% | DOWN |
| 12-26 09:30–09:45 | $1,567.07 | $1,563.56 | -0.224% | DOWN |
| 12-26 09:15–09:30 | $1,568.42 | $1,567.07 | -0.086% | DOWN |
| 12-26 09:00–09:15 | $1,566.68 | $1,568.42 | +0.111% | UP |
| 12-26 08:45–09:00 | $1,565.36 | $1,566.68 | +0.084% | UP |
| 12-26 08:30–08:45 | $1,566.10 | $1,565.36 | -0.047% | DOWN |

Updated 2026-12-26 10:34 UTC. Data: `data/kalshi/windows15.csv`.
