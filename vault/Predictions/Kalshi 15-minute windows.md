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

- Windows on record: 662 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 40 up (YES) / 56 down (NO)
- Last 7 days: 312 up / 350 down (47% up)
- Typical move last 24h: ±0.202%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-21 20:15–20:30 | $44,755.79 | $44,557.46 | -0.443% | DOWN |
| 12-21 20:00–20:15 | $44,785.83 | $44,755.79 | -0.067% | DOWN |
| 12-21 19:45–20:00 | $44,786.19 | $44,785.83 | -0.001% | DOWN |
| 12-21 19:30–19:45 | $44,705.46 | $44,786.19 | +0.181% | UP |
| 12-21 19:15–19:30 | $44,772.88 | $44,705.46 | -0.151% | DOWN |
| 12-21 19:00–19:15 | $44,795.22 | $44,772.88 | -0.050% | DOWN |
| 12-21 18:45–19:00 | $44,766.81 | $44,795.22 | +0.064% | UP |
| 12-21 18:30–18:45 | $44,750.30 | $44,766.81 | +0.037% | UP |

## ETH

- Windows on record: 662 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 46 up (YES) / 50 down (NO)
- Last 7 days: 340 up / 322 down (51% up)
- Typical move last 24h: ±0.223%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-21 20:15–20:30 | $1,475.94 | $1,463.32 | -0.855% | DOWN |
| 12-21 20:00–20:15 | $1,477.45 | $1,475.94 | -0.102% | DOWN |
| 12-21 19:45–20:00 | $1,476.89 | $1,477.45 | +0.038% | UP |
| 12-21 19:30–19:45 | $1,474.59 | $1,476.89 | +0.156% | UP |
| 12-21 19:15–19:30 | $1,477.76 | $1,474.59 | -0.214% | DOWN |
| 12-21 19:00–19:15 | $1,473.95 | $1,477.76 | +0.259% | UP |
| 12-21 18:45–19:00 | $1,478.45 | $1,473.95 | -0.304% | DOWN |
| 12-21 18:30–18:45 | $1,478.54 | $1,478.45 | -0.006% | DOWN |

Updated 2026-12-21 20:33 UTC. Data: `data/kalshi/windows15.csv`.
