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

- Windows on record: 1378 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 47 up (YES) / 49 down (NO)
- Last 7 days: 350 up / 322 down (52% up)
- Typical move last 24h: ±0.166%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-29 09:15–09:30 | $48,753.33 | $48,732.73 | -0.042% | DOWN |
| 12-29 09:00–09:15 | $48,639.72 | $48,753.33 | +0.234% | UP |
| 12-29 08:45–09:00 | $48,770.80 | $48,639.72 | -0.269% | DOWN |
| 12-29 08:30–08:45 | $48,585.93 | $48,770.80 | +0.381% | UP |
| 12-29 08:15–08:30 | $48,500.40 | $48,585.93 | +0.176% | UP |
| 12-29 08:00–08:15 | $48,456.70 | $48,500.40 | +0.090% | UP |
| 12-29 07:45–08:00 | $48,561.74 | $48,456.70 | -0.216% | DOWN |
| 12-29 07:30–07:45 | $48,813.08 | $48,561.74 | -0.515% | DOWN |

## ETH

- Windows on record: 1378 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 47 up (YES) / 49 down (NO)
- Last 7 days: 356 up / 316 down (53% up)
- Typical move last 24h: ±0.181%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-29 09:15–09:30 | $1,561.02 | $1,560.84 | -0.011% | DOWN |
| 12-29 09:00–09:15 | $1,558.80 | $1,561.02 | +0.142% | UP |
| 12-29 08:45–09:00 | $1,563.67 | $1,558.80 | -0.311% | DOWN |
| 12-29 08:30–08:45 | $1,557.03 | $1,563.67 | +0.426% | UP |
| 12-29 08:15–08:30 | $1,553.56 | $1,557.03 | +0.223% | UP |
| 12-29 08:00–08:15 | $1,554.18 | $1,553.56 | -0.040% | DOWN |
| 12-29 07:45–08:00 | $1,557.49 | $1,554.18 | -0.212% | DOWN |
| 12-29 07:30–07:45 | $1,567.05 | $1,557.49 | -0.610% | DOWN |

Updated 2026-12-29 09:33 UTC. Data: `data/kalshi/windows15.csv`.
