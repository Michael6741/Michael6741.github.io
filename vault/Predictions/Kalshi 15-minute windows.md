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

- Windows on record: 1618 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 46 up (YES) / 50 down (NO)
- Last 7 days: 339 up / 333 down (50% up)
- Typical move last 24h: ±0.266%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-31 23:15–23:30 | $49,241.85 | $49,179.12 | -0.127% | DOWN |
| 12-31 23:00–23:15 | $49,520.07 | $49,241.85 | -0.562% | DOWN |
| 12-31 22:45–23:00 | $49,599.70 | $49,520.07 | -0.161% | DOWN |
| 12-31 22:30–22:45 | $49,521.32 | $49,599.70 | +0.158% | UP |
| 12-31 22:15–22:30 | $49,559.01 | $49,521.32 | -0.076% | DOWN |
| 12-31 22:00–22:15 | $49,353.75 | $49,559.01 | +0.416% | UP |
| 12-31 21:45–22:00 | $49,382.56 | $49,353.75 | -0.058% | DOWN |
| 12-31 21:30–21:45 | $49,365.99 | $49,382.56 | +0.034% | UP |

## ETH

- Windows on record: 1618 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 346 up / 326 down (51% up)
- Typical move last 24h: ±0.259%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-31 23:15–23:30 | $1,595.32 | $1,594.26 | -0.066% | DOWN |
| 12-31 23:00–23:15 | $1,604.92 | $1,595.32 | -0.598% | DOWN |
| 12-31 22:45–23:00 | $1,607.56 | $1,604.92 | -0.164% | DOWN |
| 12-31 22:30–22:45 | $1,603.27 | $1,607.56 | +0.268% | UP |
| 12-31 22:15–22:30 | $1,603.23 | $1,603.27 | +0.003% | UP |
| 12-31 22:00–22:15 | $1,594.22 | $1,603.23 | +0.565% | UP |
| 12-31 21:45–22:00 | $1,596.64 | $1,594.22 | -0.152% | DOWN |
| 12-31 21:30–21:45 | $1,594.57 | $1,596.64 | +0.130% | UP |

Updated 2026-12-31 23:34 UTC. Data: `data/kalshi/windows15.csv`.
