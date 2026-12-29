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

- Windows on record: 1382 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 47 up (YES) / 49 down (NO)
- Last 7 days: 348 up / 324 down (52% up)
- Typical move last 24h: ±0.169%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-29 10:15–10:30 | $48,561.61 | $48,525.13 | -0.075% | DOWN |
| 12-29 10:00–10:15 | $48,611.06 | $48,561.61 | -0.102% | DOWN |
| 12-29 09:45–10:00 | $48,600.69 | $48,611.06 | +0.021% | UP |
| 12-29 09:30–09:45 | $48,732.73 | $48,600.69 | -0.271% | DOWN |
| 12-29 09:15–09:30 | $48,753.33 | $48,732.73 | -0.042% | DOWN |
| 12-29 09:00–09:15 | $48,639.72 | $48,753.33 | +0.234% | UP |
| 12-29 08:45–09:00 | $48,770.80 | $48,639.72 | -0.269% | DOWN |
| 12-29 08:30–08:45 | $48,585.93 | $48,770.80 | +0.381% | UP |

## ETH

- Windows on record: 1382 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 46 up (YES) / 50 down (NO)
- Last 7 days: 354 up / 318 down (53% up)
- Typical move last 24h: ±0.181%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-29 10:15–10:30 | $1,556.06 | $1,556.03 | -0.002% | DOWN |
| 12-29 10:00–10:15 | $1,557.20 | $1,556.06 | -0.073% | DOWN |
| 12-29 09:45–10:00 | $1,556.39 | $1,557.20 | +0.052% | UP |
| 12-29 09:30–09:45 | $1,560.84 | $1,556.39 | -0.285% | DOWN |
| 12-29 09:15–09:30 | $1,561.02 | $1,560.84 | -0.011% | DOWN |
| 12-29 09:00–09:15 | $1,558.80 | $1,561.02 | +0.142% | UP |
| 12-29 08:45–09:00 | $1,563.67 | $1,558.80 | -0.311% | DOWN |
| 12-29 08:30–08:45 | $1,557.03 | $1,563.67 | +0.426% | UP |

Updated 2026-12-29 10:33 UTC. Data: `data/kalshi/windows15.csv`.
