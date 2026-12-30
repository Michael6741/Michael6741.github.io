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

- Windows on record: 1514 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 342 up / 330 down (51% up)
- Typical move last 24h: ±0.174%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-30 19:15–19:30 | $48,279.10 | $48,243.62 | -0.073% | DOWN |
| 12-30 19:00–19:15 | $48,270.57 | $48,279.10 | +0.018% | UP |
| 12-30 18:45–19:00 | $48,415.31 | $48,270.57 | -0.299% | DOWN |
| 12-30 18:30–18:45 | $48,391.82 | $48,415.31 | +0.049% | UP |
| 12-30 18:15–18:30 | $48,159.83 | $48,391.82 | +0.482% | UP |
| 12-30 18:00–18:15 | $48,356.37 | $48,159.83 | -0.406% | DOWN |
| 12-30 17:45–18:00 | $48,526.70 | $48,356.37 | -0.351% | DOWN |
| 12-30 17:30–17:45 | $48,620.71 | $48,526.70 | -0.193% | DOWN |

## ETH

- Windows on record: 1514 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 52 up (YES) / 44 down (NO)
- Last 7 days: 347 up / 325 down (52% up)
- Typical move last 24h: ±0.202%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-30 19:15–19:30 | $1,557.85 | $1,554.31 | -0.227% | DOWN |
| 12-30 19:00–19:15 | $1,557.24 | $1,557.85 | +0.039% | UP |
| 12-30 18:45–19:00 | $1,562.93 | $1,557.24 | -0.364% | DOWN |
| 12-30 18:30–18:45 | $1,560.63 | $1,562.93 | +0.147% | UP |
| 12-30 18:15–18:30 | $1,549.77 | $1,560.63 | +0.701% | UP |
| 12-30 18:00–18:15 | $1,556.47 | $1,549.77 | -0.430% | DOWN |
| 12-30 17:45–18:00 | $1,563.95 | $1,556.47 | -0.478% | DOWN |
| 12-30 17:30–17:45 | $1,566.77 | $1,563.95 | -0.180% | DOWN |

Updated 2026-12-30 19:33 UTC. Data: `data/kalshi/windows15.csv`.
