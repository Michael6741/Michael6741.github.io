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

- Windows on record: 682 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 43 up (YES) / 53 down (NO)
- Last 7 days: 320 up / 352 down (48% up)
- Typical move last 24h: ±0.179%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-22 01:15–01:30 | $44,843.25 | $44,826.50 | -0.037% | DOWN |
| 12-22 01:00–01:15 | $45,002.65 | $44,843.25 | -0.354% | DOWN |
| 12-22 00:45–01:00 | $45,027.04 | $45,002.65 | -0.054% | DOWN |
| 12-22 00:30–00:45 | $45,017.71 | $45,027.04 | +0.021% | UP |
| 12-22 00:15–00:30 | $44,930.65 | $45,017.71 | +0.194% | UP |
| 12-22 00:00–00:15 | $44,982.88 | $44,930.65 | -0.116% | DOWN |
| 12-21 23:45–00:00 | $44,936.45 | $44,982.88 | +0.103% | UP |
| 12-21 23:30–23:45 | $44,887.71 | $44,936.45 | +0.109% | UP |

## ETH

- Windows on record: 682 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 349 up / 323 down (52% up)
- Typical move last 24h: ±0.207%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-22 01:15–01:30 | $1,479.52 | $1,477.68 | -0.124% | DOWN |
| 12-22 01:00–01:15 | $1,484.22 | $1,479.52 | -0.317% | DOWN |
| 12-22 00:45–01:00 | $1,486.11 | $1,484.22 | -0.127% | DOWN |
| 12-22 00:30–00:45 | $1,485.75 | $1,486.11 | +0.024% | UP |
| 12-22 00:15–00:30 | $1,482.65 | $1,485.75 | +0.209% | UP |
| 12-22 00:00–00:15 | $1,485.76 | $1,482.65 | -0.209% | DOWN |
| 12-21 23:45–00:00 | $1,483.42 | $1,485.76 | +0.158% | UP |
| 12-21 23:30–23:45 | $1,480.44 | $1,483.42 | +0.201% | UP |

Updated 2026-12-22 01:31 UTC. Data: `data/kalshi/windows15.csv`.
