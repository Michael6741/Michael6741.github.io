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

- Windows on record: 386 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 44 up (YES) / 52 down (NO)
- Last 7 days: 180 up / 206 down (47% up)
- Typical move last 24h: ±0.263%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-18 23:15–23:30 | $45,684.62 | $45,692.91 | +0.018% | UP |
| 12-18 23:00–23:15 | $45,689.07 | $45,684.62 | -0.010% | DOWN |
| 12-18 22:45–23:00 | $45,866.76 | $45,689.07 | -0.387% | DOWN |
| 12-18 22:30–22:45 | $45,750.27 | $45,866.76 | +0.255% | UP |
| 12-18 22:15–22:30 | $45,880.36 | $45,750.27 | -0.283% | DOWN |
| 12-18 22:00–22:15 | $45,983.52 | $45,880.36 | -0.224% | DOWN |
| 12-18 21:45–22:00 | $45,717.31 | $45,983.52 | +0.582% | UP |
| 12-18 21:30–21:45 | $45,504.03 | $45,717.31 | +0.469% | UP |

## ETH

- Windows on record: 386 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 46 up (YES) / 50 down (NO)
- Last 7 days: 196 up / 190 down (51% up)
- Typical move last 24h: ±0.290%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-18 23:15–23:30 | $1,517.09 | $1,517.61 | +0.034% | UP |
| 12-18 23:00–23:15 | $1,519.27 | $1,517.09 | -0.143% | DOWN |
| 12-18 22:45–23:00 | $1,522.64 | $1,519.27 | -0.221% | DOWN |
| 12-18 22:30–22:45 | $1,515.34 | $1,522.64 | +0.482% | UP |
| 12-18 22:15–22:30 | $1,524.82 | $1,515.34 | -0.622% | DOWN |
| 12-18 22:00–22:15 | $1,525.31 | $1,524.82 | -0.032% | DOWN |
| 12-18 21:45–22:00 | $1,503.48 | $1,525.31 | +1.452% | UP |
| 12-18 21:30–21:45 | $1,495.14 | $1,503.48 | +0.558% | UP |

Updated 2026-12-18 23:34 UTC. Data: `data/kalshi/windows15.csv`.
