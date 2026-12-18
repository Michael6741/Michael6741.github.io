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

- Windows on record: 382 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 43 up (YES) / 53 down (NO)
- Last 7 days: 178 up / 204 down (47% up)
- Typical move last 24h: ±0.273%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-18 22:15–22:30 | $45,880.36 | $45,750.27 | -0.283% | DOWN |
| 12-18 22:00–22:15 | $45,983.52 | $45,880.36 | -0.224% | DOWN |
| 12-18 21:45–22:00 | $45,717.31 | $45,983.52 | +0.582% | UP |
| 12-18 21:30–21:45 | $45,504.03 | $45,717.31 | +0.469% | UP |
| 12-18 21:15–21:30 | $45,503.52 | $45,504.03 | +0.001% | UP |
| 12-18 21:00–21:15 | $45,611.48 | $45,503.52 | -0.237% | DOWN |
| 12-18 20:45–21:00 | $45,495.25 | $45,611.48 | +0.256% | UP |
| 12-18 20:30–20:45 | $45,625.46 | $45,495.25 | -0.285% | DOWN |

## ETH

- Windows on record: 382 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 45 up (YES) / 51 down (NO)
- Last 7 days: 194 up / 188 down (51% up)
- Typical move last 24h: ±0.298%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-18 22:15–22:30 | $1,524.82 | $1,515.34 | -0.622% | DOWN |
| 12-18 22:00–22:15 | $1,525.31 | $1,524.82 | -0.032% | DOWN |
| 12-18 21:45–22:00 | $1,503.48 | $1,525.31 | +1.452% | UP |
| 12-18 21:30–21:45 | $1,495.14 | $1,503.48 | +0.558% | UP |
| 12-18 21:15–21:30 | $1,493.98 | $1,495.14 | +0.078% | UP |
| 12-18 21:00–21:15 | $1,496.59 | $1,493.98 | -0.174% | DOWN |
| 12-18 20:45–21:00 | $1,494.74 | $1,496.59 | +0.124% | UP |
| 12-18 20:30–20:45 | $1,498.07 | $1,494.74 | -0.222% | DOWN |

Updated 2026-12-18 22:34 UTC. Data: `data/kalshi/windows15.csv`.
