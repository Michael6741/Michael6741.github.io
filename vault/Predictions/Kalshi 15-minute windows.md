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

- Windows on record: 474 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 52 up (YES) / 44 down (NO)
- Last 7 days: 228 up / 246 down (48% up)
- Typical move last 24h: ±0.178%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-19 21:15–21:30 | $47,171.85 | $47,154.30 | -0.037% | DOWN |
| 12-19 21:00–21:15 | $46,958.96 | $47,171.85 | +0.453% | UP |
| 12-19 20:45–21:00 | $46,991.92 | $46,958.96 | -0.070% | DOWN |
| 12-19 20:30–20:45 | $46,957.80 | $46,991.92 | +0.073% | UP |
| 12-19 20:15–20:30 | $46,893.76 | $46,957.80 | +0.137% | UP |
| 12-19 20:00–20:15 | $46,878.33 | $46,893.76 | +0.033% | UP |
| 12-19 19:45–20:00 | $47,001.88 | $46,878.33 | -0.263% | DOWN |
| 12-19 19:30–19:45 | $46,995.68 | $47,001.88 | +0.013% | UP |

## ETH

- Windows on record: 474 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 243 up / 231 down (51% up)
- Typical move last 24h: ±0.237%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-19 21:15–21:30 | $1,556.79 | $1,556.40 | -0.025% | DOWN |
| 12-19 21:00–21:15 | $1,548.02 | $1,556.79 | +0.567% | UP |
| 12-19 20:45–21:00 | $1,547.78 | $1,548.02 | +0.015% | UP |
| 12-19 20:30–20:45 | $1,546.12 | $1,547.78 | +0.107% | UP |
| 12-19 20:15–20:30 | $1,543.25 | $1,546.12 | +0.186% | UP |
| 12-19 20:00–20:15 | $1,542.66 | $1,543.25 | +0.038% | UP |
| 12-19 19:45–20:00 | $1,547.76 | $1,542.66 | -0.330% | DOWN |
| 12-19 19:30–19:45 | $1,548.91 | $1,547.76 | -0.074% | DOWN |

Updated 2026-12-19 21:33 UTC. Data: `data/kalshi/windows15.csv`.
