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

- Windows on record: 162 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 45 up (YES) / 51 down (NO)
- Last 7 days: 73 up / 89 down (45% up)
- Typical move last 24h: ±0.292%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-16 13:15–13:30 | $43,876.76 | $43,871.39 | -0.012% | DOWN |
| 12-16 13:00–13:15 | $44,073.82 | $43,876.76 | -0.447% | DOWN |
| 12-16 12:45–13:00 | $44,186.26 | $44,073.82 | -0.255% | DOWN |
| 12-16 12:30–12:45 | $44,181.76 | $44,186.26 | +0.010% | UP |
| 12-16 12:15–12:30 | $44,027.57 | $44,181.76 | +0.350% | UP |
| 12-16 12:00–12:15 | $43,911.60 | $44,027.57 | +0.264% | UP |
| 12-16 11:45–12:00 | $43,872.89 | $43,911.60 | +0.088% | UP |
| 12-16 11:30–11:45 | $43,985.61 | $43,872.89 | -0.256% | DOWN |

## ETH

- Windows on record: 162 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 47 up (YES) / 49 down (NO)
- Last 7 days: 79 up / 83 down (49% up)
- Typical move last 24h: ±0.276%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-16 13:15–13:30 | $1,370.94 | $1,371.62 | +0.050% | UP |
| 12-16 13:00–13:15 | $1,375.55 | $1,370.94 | -0.335% | DOWN |
| 12-16 12:45–13:00 | $1,373.99 | $1,375.55 | +0.114% | UP |
| 12-16 12:30–12:45 | $1,373.61 | $1,373.99 | +0.028% | UP |
| 12-16 12:15–12:30 | $1,372.60 | $1,373.61 | +0.074% | UP |
| 12-16 12:00–12:15 | $1,374.02 | $1,372.60 | -0.103% | DOWN |
| 12-16 11:45–12:00 | $1,373.78 | $1,374.02 | +0.018% | UP |
| 12-16 11:30–11:45 | $1,377.66 | $1,373.78 | -0.282% | DOWN |

Updated 2026-12-16 13:31 UTC. Data: `data/kalshi/windows15.csv`.
