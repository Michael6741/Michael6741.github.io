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

- Windows on record: 1270 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 349 up / 323 down (52% up)
- Typical move last 24h: ±0.178%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-28 06:15–06:30 | $48,346.04 | $48,370.02 | +0.050% | UP |
| 12-28 06:00–06:15 | $48,338.06 | $48,346.04 | +0.017% | UP |
| 12-28 05:45–06:00 | $48,348.82 | $48,338.06 | -0.022% | DOWN |
| 12-28 05:30–05:45 | $48,293.76 | $48,348.82 | +0.114% | UP |
| 12-28 05:15–05:30 | $48,275.14 | $48,293.76 | +0.039% | UP |
| 12-28 05:00–05:15 | $48,290.14 | $48,275.14 | -0.031% | DOWN |
| 12-28 04:45–05:00 | $48,322.95 | $48,290.14 | -0.068% | DOWN |
| 12-28 04:30–04:45 | $48,276.98 | $48,322.95 | +0.095% | UP |

## ETH

- Windows on record: 1270 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 359 up / 313 down (53% up)
- Typical move last 24h: ±0.179%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-28 06:15–06:30 | $1,553.39 | $1,554.47 | +0.070% | UP |
| 12-28 06:00–06:15 | $1,554.51 | $1,553.39 | -0.072% | DOWN |
| 12-28 05:45–06:00 | $1,555.52 | $1,554.51 | -0.065% | DOWN |
| 12-28 05:30–05:45 | $1,554.55 | $1,555.52 | +0.062% | UP |
| 12-28 05:15–05:30 | $1,554.03 | $1,554.55 | +0.034% | UP |
| 12-28 05:00–05:15 | $1,556.44 | $1,554.03 | -0.155% | DOWN |
| 12-28 04:45–05:00 | $1,556.02 | $1,556.44 | +0.027% | UP |
| 12-28 04:30–04:45 | $1,554.85 | $1,556.02 | +0.075% | UP |

Updated 2026-12-28 06:34 UTC. Data: `data/kalshi/windows15.csv`.
