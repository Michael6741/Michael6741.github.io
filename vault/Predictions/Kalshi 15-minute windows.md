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

- Windows on record: 1722 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 46 up (YES) / 50 down (NO)
- Last 7 days: 331 up / 341 down (49% up)
- Typical move last 24h: ±0.181%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-02 01:15–01:30 | $46,946.22 | $47,082.83 | +0.291% | UP |
| 01-02 01:00–01:15 | $46,783.86 | $46,946.22 | +0.347% | UP |
| 01-02 00:45–01:00 | $46,596.72 | $46,783.86 | +0.402% | UP |
| 01-02 00:30–00:45 | $46,649.97 | $46,596.72 | -0.114% | DOWN |
| 01-02 00:15–00:30 | $46,807.23 | $46,649.97 | -0.336% | DOWN |
| 01-02 00:00–00:15 | $47,351.76 | $46,807.23 | -1.150% | DOWN |
| 01-01 23:45–00:00 | $47,261.51 | $47,351.76 | +0.191% | UP |
| 01-01 23:30–23:45 | $47,077.54 | $47,261.51 | +0.391% | UP |

## ETH

- Windows on record: 1722 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 339 up / 333 down (50% up)
- Typical move last 24h: ±0.201%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-02 01:15–01:30 | $1,541.27 | $1,546.05 | +0.310% | UP |
| 01-02 01:00–01:15 | $1,533.79 | $1,541.27 | +0.488% | UP |
| 01-02 00:45–01:00 | $1,527.72 | $1,533.79 | +0.397% | UP |
| 01-02 00:30–00:45 | $1,531.96 | $1,527.72 | -0.277% | DOWN |
| 01-02 00:15–00:30 | $1,532.59 | $1,531.96 | -0.041% | DOWN |
| 01-02 00:00–00:15 | $1,549.14 | $1,532.59 | -1.068% | DOWN |
| 01-01 23:45–00:00 | $1,547.44 | $1,549.14 | +0.110% | UP |
| 01-01 23:30–23:45 | $1,543.87 | $1,547.44 | +0.231% | UP |

Updated 2027-01-02 01:33 UTC. Data: `data/kalshi/windows15.csv`.
