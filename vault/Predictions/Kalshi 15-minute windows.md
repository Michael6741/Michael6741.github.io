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

- Windows on record: 1702 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 337 up / 335 down (50% up)
- Typical move last 24h: ±0.123%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-01 20:15–20:30 | $49,003.33 | $48,879.30 | -0.253% | DOWN |
| 01-01 20:00–20:15 | $49,036.31 | $49,003.33 | -0.067% | DOWN |
| 01-01 19:45–20:00 | $49,081.81 | $49,036.31 | -0.093% | DOWN |
| 01-01 19:30–19:45 | $49,046.63 | $49,081.81 | +0.072% | UP |
| 01-01 19:15–19:30 | $48,947.44 | $49,046.63 | +0.203% | UP |
| 01-01 19:00–19:15 | $48,973.59 | $48,947.44 | -0.053% | DOWN |
| 01-01 18:45–19:00 | $49,012.49 | $48,973.59 | -0.079% | DOWN |
| 01-01 18:30–18:45 | $49,055.82 | $49,012.49 | -0.088% | DOWN |

## ETH

- Windows on record: 1702 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 342 up / 330 down (51% up)
- Typical move last 24h: ±0.160%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-01 20:15–20:30 | $1,609.45 | $1,605.26 | -0.260% | DOWN |
| 01-01 20:00–20:15 | $1,609.42 | $1,609.45 | +0.002% | UP |
| 01-01 19:45–20:00 | $1,612.93 | $1,609.42 | -0.218% | DOWN |
| 01-01 19:30–19:45 | $1,610.43 | $1,612.93 | +0.155% | UP |
| 01-01 19:15–19:30 | $1,609.32 | $1,610.43 | +0.069% | UP |
| 01-01 19:00–19:15 | $1,613.23 | $1,609.32 | -0.242% | DOWN |
| 01-01 18:45–19:00 | $1,614.55 | $1,613.23 | -0.082% | DOWN |
| 01-01 18:30–18:45 | $1,614.78 | $1,614.55 | -0.014% | DOWN |

Updated 2027-01-01 20:33 UTC. Data: `data/kalshi/windows15.csv`.
