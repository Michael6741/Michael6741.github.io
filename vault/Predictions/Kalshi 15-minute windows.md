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

- Windows on record: 1622 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 340 up / 332 down (51% up)
- Typical move last 24h: ±0.239%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-01 00:15–00:30 | $49,374.39 | $49,393.82 | +0.039% | UP |
| 01-01 00:00–00:15 | $49,327.74 | $49,374.39 | +0.095% | UP |
| 12-31 23:45–00:00 | $49,217.02 | $49,327.74 | +0.225% | UP |
| 12-31 23:30–23:45 | $49,179.12 | $49,217.02 | +0.077% | UP |
| 12-31 23:15–23:30 | $49,241.85 | $49,179.12 | -0.127% | DOWN |
| 12-31 23:00–23:15 | $49,520.07 | $49,241.85 | -0.562% | DOWN |
| 12-31 22:45–23:00 | $49,599.70 | $49,520.07 | -0.161% | DOWN |
| 12-31 22:30–22:45 | $49,521.32 | $49,599.70 | +0.158% | UP |

## ETH

- Windows on record: 1622 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 345 up / 327 down (51% up)
- Typical move last 24h: ±0.236%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-01 00:15–00:30 | $1,601.67 | $1,599.64 | -0.127% | DOWN |
| 01-01 00:00–00:15 | $1,597.36 | $1,601.67 | +0.270% | UP |
| 12-31 23:45–00:00 | $1,593.94 | $1,597.36 | +0.215% | UP |
| 12-31 23:30–23:45 | $1,594.26 | $1,593.94 | -0.020% | DOWN |
| 12-31 23:15–23:30 | $1,595.32 | $1,594.26 | -0.066% | DOWN |
| 12-31 23:00–23:15 | $1,604.92 | $1,595.32 | -0.598% | DOWN |
| 12-31 22:45–23:00 | $1,607.56 | $1,604.92 | -0.164% | DOWN |
| 12-31 22:30–22:45 | $1,603.27 | $1,607.56 | +0.268% | UP |

Updated 2027-01-01 00:44 UTC. Data: `data/kalshi/windows15.csv`.
