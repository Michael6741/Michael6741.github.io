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

- Windows on record: 206 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 95 up / 111 down (46% up)
- Typical move last 24h: ±0.251%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-17 00:15–00:30 | $43,977.54 | $44,094.24 | +0.265% | UP |
| 12-17 00:00–00:15 | $43,980.29 | $43,977.54 | -0.006% | DOWN |
| 12-16 23:45–00:00 | $43,894.70 | $43,980.29 | +0.195% | UP |
| 12-16 23:30–23:45 | $43,977.39 | $43,894.70 | -0.188% | DOWN |
| 12-16 23:15–23:30 | $43,905.44 | $43,977.39 | +0.164% | UP |
| 12-16 23:00–23:15 | $43,881.66 | $43,905.44 | +0.054% | UP |
| 12-16 22:45–23:00 | $44,039.19 | $43,881.66 | -0.358% | DOWN |
| 12-16 22:30–22:45 | $44,032.11 | $44,039.19 | +0.016% | UP |

## ETH

- Windows on record: 206 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 52 up (YES) / 44 down (NO)
- Last 7 days: 103 up / 103 down (50% up)
- Typical move last 24h: ±0.262%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-17 00:15–00:30 | $1,357.34 | $1,361.79 | +0.328% | UP |
| 12-17 00:00–00:15 | $1,359.01 | $1,357.34 | -0.123% | DOWN |
| 12-16 23:45–00:00 | $1,353.81 | $1,359.01 | +0.384% | UP |
| 12-16 23:30–23:45 | $1,355.84 | $1,353.81 | -0.150% | DOWN |
| 12-16 23:15–23:30 | $1,354.17 | $1,355.84 | +0.123% | UP |
| 12-16 23:00–23:15 | $1,354.44 | $1,354.17 | -0.020% | DOWN |
| 12-16 22:45–23:00 | $1,357.01 | $1,354.44 | -0.189% | DOWN |
| 12-16 22:30–22:45 | $1,351.16 | $1,357.01 | +0.433% | UP |

Updated 2026-12-17 00:34 UTC. Data: `data/kalshi/windows15.csv`.
