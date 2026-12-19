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

- Windows on record: 462 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 219 up / 243 down (47% up)
- Typical move last 24h: ±0.177%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-19 18:15–18:30 | $46,692.62 | $46,699.38 | +0.015% | UP |
| 12-19 18:00–18:15 | $46,794.43 | $46,692.62 | -0.218% | DOWN |
| 12-19 17:45–18:00 | $46,839.94 | $46,794.43 | -0.097% | DOWN |
| 12-19 17:30–17:45 | $46,760.32 | $46,839.94 | +0.170% | UP |
| 12-19 17:15–17:30 | $46,974.81 | $46,760.32 | -0.457% | DOWN |
| 12-19 17:00–17:15 | $47,122.62 | $46,974.81 | -0.314% | DOWN |
| 12-19 16:45–17:00 | $47,179.55 | $47,122.62 | -0.121% | DOWN |
| 12-19 16:30–16:45 | $47,162.51 | $47,179.55 | +0.036% | UP |

## ETH

- Windows on record: 462 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 47 up (YES) / 49 down (NO)
- Last 7 days: 234 up / 228 down (51% up)
- Typical move last 24h: ±0.234%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-19 18:15–18:30 | $1,536.32 | $1,537.70 | +0.090% | UP |
| 12-19 18:00–18:15 | $1,543.13 | $1,536.32 | -0.441% | DOWN |
| 12-19 17:45–18:00 | $1,543.94 | $1,543.13 | -0.052% | DOWN |
| 12-19 17:30–17:45 | $1,538.61 | $1,543.94 | +0.346% | UP |
| 12-19 17:15–17:30 | $1,557.24 | $1,538.61 | -1.196% | DOWN |
| 12-19 17:00–17:15 | $1,560.53 | $1,557.24 | -0.211% | DOWN |
| 12-19 16:45–17:00 | $1,563.04 | $1,560.53 | -0.161% | DOWN |
| 12-19 16:30–16:45 | $1,561.48 | $1,563.04 | +0.100% | UP |

Updated 2026-12-19 18:34 UTC. Data: `data/kalshi/windows15.csv`.
