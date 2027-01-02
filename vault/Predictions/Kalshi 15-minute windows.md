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

- Windows on record: 1726 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 46 up (YES) / 50 down (NO)
- Last 7 days: 331 up / 341 down (49% up)
- Typical move last 24h: ±0.180%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-02 02:15–02:30 | $47,188.65 | $47,175.60 | -0.028% | DOWN |
| 01-02 02:00–02:15 | $47,132.51 | $47,188.65 | +0.119% | UP |
| 01-02 01:45–02:00 | $47,154.74 | $47,132.51 | -0.047% | DOWN |
| 01-02 01:30–01:45 | $47,082.83 | $47,154.74 | +0.153% | UP |
| 01-02 01:15–01:30 | $46,946.22 | $47,082.83 | +0.291% | UP |
| 01-02 01:00–01:15 | $46,783.86 | $46,946.22 | +0.347% | UP |
| 01-02 00:45–01:00 | $46,596.72 | $46,783.86 | +0.402% | UP |
| 01-02 00:30–00:45 | $46,649.97 | $46,596.72 | -0.114% | DOWN |

## ETH

- Windows on record: 1726 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 340 up / 332 down (51% up)
- Typical move last 24h: ±0.196%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-02 02:15–02:30 | $1,546.82 | $1,543.99 | -0.183% | DOWN |
| 01-02 02:00–02:15 | $1,546.71 | $1,546.82 | +0.007% | UP |
| 01-02 01:45–02:00 | $1,547.37 | $1,546.71 | -0.043% | DOWN |
| 01-02 01:30–01:45 | $1,546.05 | $1,547.37 | +0.085% | UP |
| 01-02 01:15–01:30 | $1,541.27 | $1,546.05 | +0.310% | UP |
| 01-02 01:00–01:15 | $1,533.79 | $1,541.27 | +0.488% | UP |
| 01-02 00:45–01:00 | $1,527.72 | $1,533.79 | +0.397% | UP |
| 01-02 00:30–00:45 | $1,531.96 | $1,527.72 | -0.277% | DOWN |

Updated 2027-01-02 02:35 UTC. Data: `data/kalshi/windows15.csv`.
