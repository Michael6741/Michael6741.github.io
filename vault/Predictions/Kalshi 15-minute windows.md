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

- Windows on record: 1698 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 338 up / 334 down (50% up)
- Typical move last 24h: ±0.123%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-01 19:15–19:30 | $48,947.44 | $49,046.63 | +0.203% | UP |
| 01-01 19:00–19:15 | $48,973.59 | $48,947.44 | -0.053% | DOWN |
| 01-01 18:45–19:00 | $49,012.49 | $48,973.59 | -0.079% | DOWN |
| 01-01 18:30–18:45 | $49,055.82 | $49,012.49 | -0.088% | DOWN |
| 01-01 18:15–18:30 | $49,039.42 | $49,055.82 | +0.033% | UP |
| 01-01 18:00–18:15 | $49,137.53 | $49,039.42 | -0.200% | DOWN |
| 01-01 17:45–18:00 | $49,206.24 | $49,137.53 | -0.140% | DOWN |
| 01-01 17:30–17:45 | $49,216.77 | $49,206.24 | -0.021% | DOWN |

## ETH

- Windows on record: 1698 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 343 up / 329 down (51% up)
- Typical move last 24h: ±0.161%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-01 19:15–19:30 | $1,609.32 | $1,610.43 | +0.069% | UP |
| 01-01 19:00–19:15 | $1,613.23 | $1,609.32 | -0.242% | DOWN |
| 01-01 18:45–19:00 | $1,614.55 | $1,613.23 | -0.082% | DOWN |
| 01-01 18:30–18:45 | $1,614.78 | $1,614.55 | -0.014% | DOWN |
| 01-01 18:15–18:30 | $1,613.54 | $1,614.78 | +0.077% | UP |
| 01-01 18:00–18:15 | $1,618.38 | $1,613.54 | -0.299% | DOWN |
| 01-01 17:45–18:00 | $1,620.41 | $1,618.38 | -0.125% | DOWN |
| 01-01 17:30–17:45 | $1,622.15 | $1,620.41 | -0.107% | DOWN |

Updated 2027-01-01 19:33 UTC. Data: `data/kalshi/windows15.csv`.
