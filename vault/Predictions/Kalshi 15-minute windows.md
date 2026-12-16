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

- Windows on record: 197 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 47 up (YES) / 49 down (NO)
- Last 7 days: 90 up / 107 down (46% up)
- Typical move last 24h: ±0.282%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-16 22:00–22:15 | $43,910.78 | $44,040.10 | +0.294% | UP |
| 12-16 21:45–22:00 | $43,966.83 | $43,910.78 | -0.128% | DOWN |
| 12-16 21:30–21:45 | $43,932.24 | $43,966.83 | +0.079% | UP |
| 12-16 21:15–21:30 | $43,815.21 | $43,932.24 | +0.267% | UP |
| 12-16 21:00–21:15 | $43,761.00 | $43,815.21 | +0.124% | UP |
| 12-16 20:45–21:00 | $43,716.85 | $43,761.00 | +0.101% | UP |
| 12-16 20:30–20:45 | $43,749.95 | $43,716.85 | -0.076% | DOWN |
| 12-16 20:15–20:30 | $43,710.98 | $43,749.95 | +0.089% | UP |

## ETH

- Windows on record: 197 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 99 up / 98 down (50% up)
- Typical move last 24h: ±0.282%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-16 22:00–22:15 | $1,348.61 | $1,351.89 | +0.243% | UP |
| 12-16 21:45–22:00 | $1,349.71 | $1,348.61 | -0.082% | DOWN |
| 12-16 21:30–21:45 | $1,350.55 | $1,349.71 | -0.062% | DOWN |
| 12-16 21:15–21:30 | $1,349.77 | $1,350.55 | +0.058% | UP |
| 12-16 21:00–21:15 | $1,352.54 | $1,349.77 | -0.205% | DOWN |
| 12-16 20:45–21:00 | $1,349.51 | $1,352.54 | +0.225% | UP |
| 12-16 20:30–20:45 | $1,351.96 | $1,349.51 | -0.181% | DOWN |
| 12-16 20:15–20:30 | $1,351.95 | $1,351.96 | +0.001% | UP |

Updated 2026-12-16 22:15 UTC. Data: `data/kalshi/windows15.csv`.
