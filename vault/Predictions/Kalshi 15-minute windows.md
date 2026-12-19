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

- Windows on record: 406 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 46 up (YES) / 50 down (NO)
- Last 7 days: 192 up / 214 down (47% up)
- Typical move last 24h: ±0.258%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-19 04:15–04:30 | $46,963.35 | $46,937.32 | -0.055% | DOWN |
| 12-19 04:00–04:15 | $46,893.50 | $46,963.35 | +0.149% | UP |
| 12-19 03:45–04:00 | $46,884.43 | $46,893.50 | +0.019% | UP |
| 12-19 03:30–03:45 | $46,875.99 | $46,884.43 | +0.018% | UP |
| 12-19 03:15–03:30 | $46,707.79 | $46,875.99 | +0.360% | UP |
| 12-19 03:00–03:15 | $46,720.62 | $46,707.79 | -0.028% | DOWN |
| 12-19 02:45–03:00 | $46,876.83 | $46,720.62 | -0.333% | DOWN |
| 12-19 02:30–02:45 | $46,926.01 | $46,876.83 | -0.105% | DOWN |

## ETH

- Windows on record: 406 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 47 up (YES) / 49 down (NO)
- Last 7 days: 207 up / 199 down (51% up)
- Typical move last 24h: ±0.280%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-19 04:15–04:30 | $1,557.77 | $1,555.63 | -0.137% | DOWN |
| 12-19 04:00–04:15 | $1,557.15 | $1,557.77 | +0.040% | UP |
| 12-19 03:45–04:00 | $1,560.17 | $1,557.15 | -0.194% | DOWN |
| 12-19 03:30–03:45 | $1,556.33 | $1,560.17 | +0.247% | UP |
| 12-19 03:15–03:30 | $1,554.38 | $1,556.33 | +0.126% | UP |
| 12-19 03:00–03:15 | $1,553.74 | $1,554.38 | +0.041% | UP |
| 12-19 02:45–03:00 | $1,566.34 | $1,553.74 | -0.804% | DOWN |
| 12-19 02:30–02:45 | $1,564.80 | $1,566.34 | +0.098% | UP |

Updated 2026-12-19 04:33 UTC. Data: `data/kalshi/windows15.csv`.
