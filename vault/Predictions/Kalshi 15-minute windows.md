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

- Windows on record: 1130 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 346 up / 326 down (51% up)
- Typical move last 24h: ±0.154%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-26 19:15–19:30 | $49,429.40 | $49,427.25 | -0.004% | DOWN |
| 12-26 19:00–19:15 | $49,582.08 | $49,429.40 | -0.308% | DOWN |
| 12-26 18:45–19:00 | $49,627.17 | $49,582.08 | -0.091% | DOWN |
| 12-26 18:30–18:45 | $49,605.52 | $49,627.17 | +0.044% | UP |
| 12-26 18:15–18:30 | $49,531.45 | $49,605.52 | +0.149% | UP |
| 12-26 18:00–18:15 | $49,336.75 | $49,531.45 | +0.395% | UP |
| 12-26 17:45–18:00 | $49,359.72 | $49,336.75 | -0.046% | DOWN |
| 12-26 17:30–17:45 | $49,374.33 | $49,359.72 | -0.030% | DOWN |

## ETH

- Windows on record: 1130 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 361 up / 311 down (54% up)
- Typical move last 24h: ±0.164%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-26 19:15–19:30 | $1,577.05 | $1,578.63 | +0.100% | UP |
| 12-26 19:00–19:15 | $1,581.60 | $1,577.05 | -0.288% | DOWN |
| 12-26 18:45–19:00 | $1,582.76 | $1,581.60 | -0.073% | DOWN |
| 12-26 18:30–18:45 | $1,583.49 | $1,582.76 | -0.046% | DOWN |
| 12-26 18:15–18:30 | $1,582.85 | $1,583.49 | +0.040% | UP |
| 12-26 18:00–18:15 | $1,576.63 | $1,582.85 | +0.395% | UP |
| 12-26 17:45–18:00 | $1,576.93 | $1,576.63 | -0.019% | DOWN |
| 12-26 17:30–17:45 | $1,578.22 | $1,576.93 | -0.082% | DOWN |

Updated 2026-12-26 19:33 UTC. Data: `data/kalshi/windows15.csv`.
