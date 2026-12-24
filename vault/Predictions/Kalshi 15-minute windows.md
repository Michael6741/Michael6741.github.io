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

- Windows on record: 930 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 53 up (YES) / 43 down (NO)
- Last 7 days: 338 up / 334 down (50% up)
- Typical move last 24h: ±0.183%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-24 17:15–17:30 | $49,739.84 | $49,686.01 | -0.108% | DOWN |
| 12-24 17:00–17:15 | $49,762.15 | $49,739.84 | -0.045% | DOWN |
| 12-24 16:45–17:00 | $49,721.68 | $49,762.15 | +0.081% | UP |
| 12-24 16:30–16:45 | $49,652.08 | $49,721.68 | +0.140% | UP |
| 12-24 16:15–16:30 | $49,688.09 | $49,652.08 | -0.072% | DOWN |
| 12-24 16:00–16:15 | $49,375.05 | $49,688.09 | +0.634% | UP |
| 12-24 15:45–16:00 | $49,300.17 | $49,375.05 | +0.152% | UP |
| 12-24 15:30–15:45 | $49,499.76 | $49,300.17 | -0.403% | DOWN |

## ETH

- Windows on record: 930 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 55 up (YES) / 41 down (NO)
- Last 7 days: 353 up / 319 down (53% up)
- Typical move last 24h: ±0.196%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-24 17:15–17:30 | $1,579.99 | $1,579.63 | -0.023% | DOWN |
| 12-24 17:00–17:15 | $1,580.92 | $1,579.99 | -0.059% | DOWN |
| 12-24 16:45–17:00 | $1,579.88 | $1,580.92 | +0.066% | UP |
| 12-24 16:30–16:45 | $1,579.31 | $1,579.88 | +0.036% | UP |
| 12-24 16:15–16:30 | $1,582.36 | $1,579.31 | -0.193% | DOWN |
| 12-24 16:00–16:15 | $1,578.33 | $1,582.36 | +0.255% | UP |
| 12-24 15:45–16:00 | $1,577.74 | $1,578.33 | +0.037% | UP |
| 12-24 15:30–15:45 | $1,590.18 | $1,577.74 | -0.782% | DOWN |

Updated 2026-12-24 17:33 UTC. Data: `data/kalshi/windows15.csv`.
