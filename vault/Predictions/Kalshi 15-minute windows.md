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

- Windows on record: 686 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 43 up (YES) / 53 down (NO)
- Last 7 days: 321 up / 351 down (48% up)
- Typical move last 24h: ±0.184%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-22 02:15–02:30 | $44,992.63 | $45,287.93 | +0.656% | UP |
| 12-22 02:00–02:15 | $44,989.06 | $44,992.63 | +0.008% | UP |
| 12-22 01:45–02:00 | $44,812.70 | $44,989.06 | +0.394% | UP |
| 12-22 01:30–01:45 | $44,826.50 | $44,812.70 | -0.031% | DOWN |
| 12-22 01:15–01:30 | $44,843.25 | $44,826.50 | -0.037% | DOWN |
| 12-22 01:00–01:15 | $45,002.65 | $44,843.25 | -0.354% | DOWN |
| 12-22 00:45–01:00 | $45,027.04 | $45,002.65 | -0.054% | DOWN |
| 12-22 00:30–00:45 | $45,017.71 | $45,027.04 | +0.021% | UP |

## ETH

- Windows on record: 686 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 350 up / 322 down (52% up)
- Typical move last 24h: ±0.213%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-22 02:15–02:30 | $1,485.34 | $1,494.06 | +0.587% | UP |
| 12-22 02:00–02:15 | $1,485.69 | $1,485.34 | -0.024% | DOWN |
| 12-22 01:45–02:00 | $1,478.37 | $1,485.69 | +0.495% | UP |
| 12-22 01:30–01:45 | $1,477.68 | $1,478.37 | +0.047% | UP |
| 12-22 01:15–01:30 | $1,479.52 | $1,477.68 | -0.124% | DOWN |
| 12-22 01:00–01:15 | $1,484.22 | $1,479.52 | -0.317% | DOWN |
| 12-22 00:45–01:00 | $1,486.11 | $1,484.22 | -0.127% | DOWN |
| 12-22 00:30–00:45 | $1,485.75 | $1,486.11 | +0.024% | UP |

Updated 2026-12-22 02:36 UTC. Data: `data/kalshi/windows15.csv`.
