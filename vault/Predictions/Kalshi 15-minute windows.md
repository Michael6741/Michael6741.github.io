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

- Windows on record: 1226 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 347 up / 325 down (52% up)
- Typical move last 24h: ±0.122%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-27 19:15–19:30 | $50,113.85 | $50,199.94 | +0.172% | UP |
| 12-27 19:00–19:15 | $50,164.99 | $50,113.85 | -0.102% | DOWN |
| 12-27 18:45–19:00 | $50,132.76 | $50,164.99 | +0.064% | UP |
| 12-27 18:30–18:45 | $50,155.86 | $50,132.76 | -0.046% | DOWN |
| 12-27 18:15–18:30 | $50,190.69 | $50,155.86 | -0.069% | DOWN |
| 12-27 18:00–18:15 | $50,169.93 | $50,190.69 | +0.041% | UP |
| 12-27 17:45–18:00 | $49,934.50 | $50,169.93 | +0.471% | UP |
| 12-27 17:30–17:45 | $49,875.59 | $49,934.50 | +0.118% | UP |

## ETH

- Windows on record: 1226 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 56 up (YES) / 40 down (NO)
- Last 7 days: 361 up / 311 down (54% up)
- Typical move last 24h: ±0.138%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-27 19:15–19:30 | $1,606.81 | $1,608.95 | +0.133% | UP |
| 12-27 19:00–19:15 | $1,606.65 | $1,606.81 | +0.010% | UP |
| 12-27 18:45–19:00 | $1,605.86 | $1,606.65 | +0.049% | UP |
| 12-27 18:30–18:45 | $1,605.37 | $1,605.86 | +0.030% | UP |
| 12-27 18:15–18:30 | $1,608.48 | $1,605.37 | -0.193% | DOWN |
| 12-27 18:00–18:15 | $1,609.69 | $1,608.48 | -0.075% | DOWN |
| 12-27 17:45–18:00 | $1,597.22 | $1,609.69 | +0.781% | UP |
| 12-27 17:30–17:45 | $1,595.92 | $1,597.22 | +0.082% | UP |

Updated 2026-12-27 19:34 UTC. Data: `data/kalshi/windows15.csv`.
