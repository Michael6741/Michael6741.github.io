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

- Windows on record: 738 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 326 up / 346 down (49% up)
- Typical move last 24h: ±0.192%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-22 15:15–15:30 | $45,438.83 | $45,365.42 | -0.162% | DOWN |
| 12-22 15:00–15:15 | $45,433.83 | $45,438.83 | +0.011% | UP |
| 12-22 14:45–15:00 | $45,333.64 | $45,433.83 | +0.221% | UP |
| 12-22 14:30–14:45 | $45,242.85 | $45,333.64 | +0.201% | UP |
| 12-22 14:15–14:30 | $45,320.97 | $45,242.85 | -0.172% | DOWN |
| 12-22 14:00–14:15 | $45,088.71 | $45,320.97 | +0.515% | UP |
| 12-22 13:45–14:00 | $45,145.55 | $45,088.71 | -0.126% | DOWN |
| 12-22 13:30–13:45 | $45,200.31 | $45,145.55 | -0.121% | DOWN |

## ETH

- Windows on record: 738 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 348 up / 324 down (52% up)
- Typical move last 24h: ±0.234%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-22 15:15–15:30 | $1,470.47 | $1,467.79 | -0.182% | DOWN |
| 12-22 15:00–15:15 | $1,472.75 | $1,470.47 | -0.155% | DOWN |
| 12-22 14:45–15:00 | $1,472.99 | $1,472.75 | -0.016% | DOWN |
| 12-22 14:30–14:45 | $1,470.73 | $1,472.99 | +0.154% | UP |
| 12-22 14:15–14:30 | $1,473.24 | $1,470.73 | -0.170% | DOWN |
| 12-22 14:00–14:15 | $1,465.39 | $1,473.24 | +0.536% | UP |
| 12-22 13:45–14:00 | $1,465.13 | $1,465.39 | +0.018% | UP |
| 12-22 13:30–13:45 | $1,467.76 | $1,465.13 | -0.179% | DOWN |

Updated 2026-12-22 15:33 UTC. Data: `data/kalshi/windows15.csv`.
