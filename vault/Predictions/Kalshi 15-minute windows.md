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

- Windows on record: 1626 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 340 up / 332 down (51% up)
- Typical move last 24h: ±0.231%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-01 01:15–01:30 | $49,193.36 | $49,164.67 | -0.058% | DOWN |
| 01-01 01:00–01:15 | $49,183.60 | $49,193.36 | +0.020% | UP |
| 01-01 00:45–01:00 | $49,182.88 | $49,183.60 | +0.002% | UP |
| 01-01 00:30–00:45 | $49,393.82 | $49,182.88 | -0.427% | DOWN |
| 01-01 00:15–00:30 | $49,374.39 | $49,393.82 | +0.039% | UP |
| 01-01 00:00–00:15 | $49,327.74 | $49,374.39 | +0.095% | UP |
| 12-31 23:45–00:00 | $49,217.02 | $49,327.74 | +0.225% | UP |
| 12-31 23:30–23:45 | $49,179.12 | $49,217.02 | +0.077% | UP |

## ETH

- Windows on record: 1626 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 344 up / 328 down (51% up)
- Typical move last 24h: ±0.238%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-01 01:15–01:30 | $1,592.37 | $1,588.88 | -0.219% | DOWN |
| 01-01 01:00–01:15 | $1,591.64 | $1,592.37 | +0.046% | UP |
| 01-01 00:45–01:00 | $1,595.55 | $1,591.64 | -0.245% | DOWN |
| 01-01 00:30–00:45 | $1,599.64 | $1,595.55 | -0.256% | DOWN |
| 01-01 00:15–00:30 | $1,601.67 | $1,599.64 | -0.127% | DOWN |
| 01-01 00:00–00:15 | $1,597.36 | $1,601.67 | +0.270% | UP |
| 12-31 23:45–00:00 | $1,593.94 | $1,597.36 | +0.215% | UP |
| 12-31 23:30–23:45 | $1,594.26 | $1,593.94 | -0.020% | DOWN |

Updated 2027-01-01 01:33 UTC. Data: `data/kalshi/windows15.csv`.
