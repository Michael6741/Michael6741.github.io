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

- Windows on record: 478 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 52 up (YES) / 44 down (NO)
- Last 7 days: 230 up / 248 down (48% up)
- Typical move last 24h: ±0.167%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-19 22:15–22:30 | $47,033.76 | $47,108.01 | +0.158% | UP |
| 12-19 22:00–22:15 | $47,178.54 | $47,033.76 | -0.307% | DOWN |
| 12-19 21:45–22:00 | $47,191.44 | $47,178.54 | -0.027% | DOWN |
| 12-19 21:30–21:45 | $47,154.30 | $47,191.44 | +0.079% | UP |
| 12-19 21:15–21:30 | $47,171.85 | $47,154.30 | -0.037% | DOWN |
| 12-19 21:00–21:15 | $46,958.96 | $47,171.85 | +0.453% | UP |
| 12-19 20:45–21:00 | $46,991.92 | $46,958.96 | -0.070% | DOWN |
| 12-19 20:30–20:45 | $46,957.80 | $46,991.92 | +0.073% | UP |

## ETH

- Windows on record: 478 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 245 up / 233 down (51% up)
- Typical move last 24h: ±0.218%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-19 22:15–22:30 | $1,555.78 | $1,558.65 | +0.184% | UP |
| 12-19 22:00–22:15 | $1,560.48 | $1,555.78 | -0.301% | DOWN |
| 12-19 21:45–22:00 | $1,561.14 | $1,560.48 | -0.042% | DOWN |
| 12-19 21:30–21:45 | $1,556.40 | $1,561.14 | +0.304% | UP |
| 12-19 21:15–21:30 | $1,556.79 | $1,556.40 | -0.025% | DOWN |
| 12-19 21:00–21:15 | $1,548.02 | $1,556.79 | +0.567% | UP |
| 12-19 20:45–21:00 | $1,547.78 | $1,548.02 | +0.015% | UP |
| 12-19 20:30–20:45 | $1,546.12 | $1,547.78 | +0.107% | UP |

Updated 2026-12-19 22:33 UTC. Data: `data/kalshi/windows15.csv`.
