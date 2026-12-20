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

- Windows on record: 526 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 251 up / 275 down (48% up)
- Typical move last 24h: ±0.137%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-20 10:15–10:30 | $46,357.62 | $46,330.11 | -0.059% | DOWN |
| 12-20 10:00–10:15 | $46,446.97 | $46,357.62 | -0.192% | DOWN |
| 12-20 09:45–10:00 | $46,526.56 | $46,446.97 | -0.171% | DOWN |
| 12-20 09:30–09:45 | $46,474.99 | $46,526.56 | +0.111% | UP |
| 12-20 09:15–09:30 | $46,389.30 | $46,474.99 | +0.185% | UP |
| 12-20 09:00–09:15 | $46,545.55 | $46,389.30 | -0.336% | DOWN |
| 12-20 08:45–09:00 | $46,532.18 | $46,545.55 | +0.029% | UP |
| 12-20 08:30–08:45 | $46,563.15 | $46,532.18 | -0.067% | DOWN |

## ETH

- Windows on record: 526 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 271 up / 255 down (52% up)
- Typical move last 24h: ±0.168%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-20 10:15–10:30 | $1,548.24 | $1,549.30 | +0.069% | UP |
| 12-20 10:00–10:15 | $1,549.03 | $1,548.24 | -0.051% | DOWN |
| 12-20 09:45–10:00 | $1,552.17 | $1,549.03 | -0.202% | DOWN |
| 12-20 09:30–09:45 | $1,550.65 | $1,552.17 | +0.098% | UP |
| 12-20 09:15–09:30 | $1,546.29 | $1,550.65 | +0.282% | UP |
| 12-20 09:00–09:15 | $1,550.93 | $1,546.29 | -0.299% | DOWN |
| 12-20 08:45–09:00 | $1,550.61 | $1,550.93 | +0.021% | UP |
| 12-20 08:30–08:45 | $1,549.76 | $1,550.61 | +0.055% | UP |

Updated 2026-12-20 10:33 UTC. Data: `data/kalshi/windows15.csv`.
