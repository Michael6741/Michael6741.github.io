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

- Windows on record: 734 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 325 up / 347 down (48% up)
- Typical move last 24h: ±0.210%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-22 14:15–14:30 | $45,320.97 | $45,242.85 | -0.172% | DOWN |
| 12-22 14:00–14:15 | $45,088.71 | $45,320.97 | +0.515% | UP |
| 12-22 13:45–14:00 | $45,145.55 | $45,088.71 | -0.126% | DOWN |
| 12-22 13:30–13:45 | $45,200.31 | $45,145.55 | -0.121% | DOWN |
| 12-22 13:15–13:30 | $45,166.10 | $45,200.31 | +0.076% | UP |
| 12-22 13:00–13:15 | $45,180.59 | $45,166.10 | -0.032% | DOWN |
| 12-22 12:45–13:00 | $45,285.41 | $45,180.59 | -0.232% | DOWN |
| 12-22 12:30–12:45 | $45,434.58 | $45,285.41 | -0.328% | DOWN |

## ETH

- Windows on record: 734 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 52 up (YES) / 44 down (NO)
- Last 7 days: 350 up / 322 down (52% up)
- Typical move last 24h: ±0.249%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-22 14:15–14:30 | $1,473.24 | $1,470.73 | -0.170% | DOWN |
| 12-22 14:00–14:15 | $1,465.39 | $1,473.24 | +0.536% | UP |
| 12-22 13:45–14:00 | $1,465.13 | $1,465.39 | +0.018% | UP |
| 12-22 13:30–13:45 | $1,467.76 | $1,465.13 | -0.179% | DOWN |
| 12-22 13:15–13:30 | $1,463.21 | $1,467.76 | +0.311% | UP |
| 12-22 13:00–13:15 | $1,463.99 | $1,463.21 | -0.053% | DOWN |
| 12-22 12:45–13:00 | $1,465.74 | $1,463.99 | -0.119% | DOWN |
| 12-22 12:30–12:45 | $1,469.69 | $1,465.74 | -0.269% | DOWN |

Updated 2026-12-22 14:35 UTC. Data: `data/kalshi/windows15.csv`.
