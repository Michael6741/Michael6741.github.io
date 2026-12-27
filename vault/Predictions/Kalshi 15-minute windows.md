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

- Windows on record: 1222 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 349 up / 323 down (52% up)
- Typical move last 24h: ±0.122%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-27 18:15–18:30 | $50,190.69 | $50,155.86 | -0.069% | DOWN |
| 12-27 18:00–18:15 | $50,169.93 | $50,190.69 | +0.041% | UP |
| 12-27 17:45–18:00 | $49,934.50 | $50,169.93 | +0.471% | UP |
| 12-27 17:30–17:45 | $49,875.59 | $49,934.50 | +0.118% | UP |
| 12-27 17:15–17:30 | $49,879.54 | $49,875.59 | -0.008% | DOWN |
| 12-27 17:00–17:15 | $49,873.33 | $49,879.54 | +0.013% | UP |
| 12-27 16:45–17:00 | $49,884.23 | $49,873.33 | -0.022% | DOWN |
| 12-27 16:30–16:45 | $49,837.74 | $49,884.23 | +0.093% | UP |

## ETH

- Windows on record: 1222 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 53 up (YES) / 43 down (NO)
- Last 7 days: 361 up / 311 down (54% up)
- Typical move last 24h: ±0.141%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-27 18:15–18:30 | $1,608.48 | $1,605.37 | -0.193% | DOWN |
| 12-27 18:00–18:15 | $1,609.69 | $1,608.48 | -0.075% | DOWN |
| 12-27 17:45–18:00 | $1,597.22 | $1,609.69 | +0.781% | UP |
| 12-27 17:30–17:45 | $1,595.92 | $1,597.22 | +0.082% | UP |
| 12-27 17:15–17:30 | $1,594.50 | $1,595.92 | +0.089% | UP |
| 12-27 17:00–17:15 | $1,594.70 | $1,594.50 | -0.013% | DOWN |
| 12-27 16:45–17:00 | $1,594.57 | $1,594.70 | +0.008% | UP |
| 12-27 16:30–16:45 | $1,593.62 | $1,594.57 | +0.060% | UP |

Updated 2026-12-27 18:33 UTC. Data: `data/kalshi/windows15.csv`.
