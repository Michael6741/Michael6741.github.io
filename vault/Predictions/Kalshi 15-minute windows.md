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

- Windows on record: 202 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 93 up / 109 down (46% up)
- Typical move last 24h: ±0.258%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-16 23:15–23:30 | $43,905.44 | $43,977.39 | +0.164% | UP |
| 12-16 23:00–23:15 | $43,881.66 | $43,905.44 | +0.054% | UP |
| 12-16 22:45–23:00 | $44,039.19 | $43,881.66 | -0.358% | DOWN |
| 12-16 22:30–22:45 | $44,032.11 | $44,039.19 | +0.016% | UP |
| 12-16 22:15–22:30 | $44,040.10 | $44,032.11 | -0.018% | DOWN |
| 12-16 22:00–22:15 | $43,910.78 | $44,040.10 | +0.294% | UP |
| 12-16 21:45–22:00 | $43,966.83 | $43,910.78 | -0.128% | DOWN |
| 12-16 21:30–21:45 | $43,932.24 | $43,966.83 | +0.079% | UP |

## ETH

- Windows on record: 202 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 101 up / 101 down (50% up)
- Typical move last 24h: ±0.266%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-16 23:15–23:30 | $1,354.17 | $1,355.84 | +0.123% | UP |
| 12-16 23:00–23:15 | $1,354.44 | $1,354.17 | -0.020% | DOWN |
| 12-16 22:45–23:00 | $1,357.01 | $1,354.44 | -0.189% | DOWN |
| 12-16 22:30–22:45 | $1,351.16 | $1,357.01 | +0.433% | UP |
| 12-16 22:15–22:30 | $1,351.89 | $1,351.16 | -0.054% | DOWN |
| 12-16 22:00–22:15 | $1,348.61 | $1,351.89 | +0.243% | UP |
| 12-16 21:45–22:00 | $1,349.71 | $1,348.61 | -0.082% | DOWN |
| 12-16 21:30–21:45 | $1,350.55 | $1,349.71 | -0.062% | DOWN |

Updated 2026-12-16 23:33 UTC. Data: `data/kalshi/windows15.csv`.
