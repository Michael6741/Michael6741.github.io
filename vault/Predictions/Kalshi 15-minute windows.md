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

- Windows on record: 1126 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 346 up / 326 down (51% up)
- Typical move last 24h: ±0.152%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-26 18:15–18:30 | $49,531.45 | $49,605.52 | +0.149% | UP |
| 12-26 18:00–18:15 | $49,336.75 | $49,531.45 | +0.395% | UP |
| 12-26 17:45–18:00 | $49,359.72 | $49,336.75 | -0.046% | DOWN |
| 12-26 17:30–17:45 | $49,374.33 | $49,359.72 | -0.030% | DOWN |
| 12-26 17:15–17:30 | $49,381.30 | $49,374.33 | -0.014% | DOWN |
| 12-26 17:00–17:15 | $49,316.98 | $49,381.30 | +0.130% | UP |
| 12-26 16:45–17:00 | $49,280.74 | $49,316.98 | +0.073% | UP |
| 12-26 16:30–16:45 | $49,284.65 | $49,280.74 | -0.008% | DOWN |

## ETH

- Windows on record: 1126 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 52 up (YES) / 44 down (NO)
- Last 7 days: 361 up / 311 down (54% up)
- Typical move last 24h: ±0.163%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-26 18:15–18:30 | $1,582.85 | $1,583.49 | +0.040% | UP |
| 12-26 18:00–18:15 | $1,576.63 | $1,582.85 | +0.395% | UP |
| 12-26 17:45–18:00 | $1,576.93 | $1,576.63 | -0.019% | DOWN |
| 12-26 17:30–17:45 | $1,578.22 | $1,576.93 | -0.082% | DOWN |
| 12-26 17:15–17:30 | $1,577.31 | $1,578.22 | +0.058% | UP |
| 12-26 17:00–17:15 | $1,575.88 | $1,577.31 | +0.091% | UP |
| 12-26 16:45–17:00 | $1,575.00 | $1,575.88 | +0.056% | UP |
| 12-26 16:30–16:45 | $1,574.47 | $1,575.00 | +0.034% | UP |

Updated 2026-12-26 18:33 UTC. Data: `data/kalshi/windows15.csv`.
