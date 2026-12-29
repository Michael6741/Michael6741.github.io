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

- Windows on record: 1384 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 46 up (YES) / 50 down (NO)
- Last 7 days: 346 up / 326 down (51% up)
- Typical move last 24h: ±0.170%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-29 10:45–11:00 | $48,315.93 | $48,277.71 | -0.079% | DOWN |
| 12-29 10:30–10:45 | $48,525.13 | $48,315.93 | -0.431% | DOWN |
| 12-29 10:15–10:30 | $48,561.61 | $48,525.13 | -0.075% | DOWN |
| 12-29 10:00–10:15 | $48,611.06 | $48,561.61 | -0.102% | DOWN |
| 12-29 09:45–10:00 | $48,600.69 | $48,611.06 | +0.021% | UP |
| 12-29 09:30–09:45 | $48,732.73 | $48,600.69 | -0.271% | DOWN |
| 12-29 09:15–09:30 | $48,753.33 | $48,732.73 | -0.042% | DOWN |
| 12-29 09:00–09:15 | $48,639.72 | $48,753.33 | +0.234% | UP |

## ETH

- Windows on record: 1384 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 45 up (YES) / 51 down (NO)
- Last 7 days: 352 up / 320 down (52% up)
- Typical move last 24h: ±0.184%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-29 10:45–11:00 | $1,550.61 | $1,547.74 | -0.185% | DOWN |
| 12-29 10:30–10:45 | $1,556.03 | $1,550.61 | -0.348% | DOWN |
| 12-29 10:15–10:30 | $1,556.06 | $1,556.03 | -0.002% | DOWN |
| 12-29 10:00–10:15 | $1,557.20 | $1,556.06 | -0.073% | DOWN |
| 12-29 09:45–10:00 | $1,556.39 | $1,557.20 | +0.052% | UP |
| 12-29 09:30–09:45 | $1,560.84 | $1,556.39 | -0.285% | DOWN |
| 12-29 09:15–09:30 | $1,561.02 | $1,560.84 | -0.011% | DOWN |
| 12-29 09:00–09:15 | $1,558.80 | $1,561.02 | +0.142% | UP |

Updated 2026-12-29 11:09 UTC. Data: `data/kalshi/windows15.csv`.
