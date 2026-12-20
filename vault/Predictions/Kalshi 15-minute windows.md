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

- Windows on record: 530 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 254 up / 276 down (48% up)
- Typical move last 24h: ±0.133%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-20 11:15–11:30 | $46,376.46 | $46,466.00 | +0.193% | UP |
| 12-20 11:00–11:15 | $46,353.42 | $46,376.46 | +0.050% | UP |
| 12-20 10:45–11:00 | $46,365.29 | $46,353.42 | -0.026% | DOWN |
| 12-20 10:30–10:45 | $46,330.11 | $46,365.29 | +0.076% | UP |
| 12-20 10:15–10:30 | $46,357.62 | $46,330.11 | -0.059% | DOWN |
| 12-20 10:00–10:15 | $46,446.97 | $46,357.62 | -0.192% | DOWN |
| 12-20 09:45–10:00 | $46,526.56 | $46,446.97 | -0.171% | DOWN |
| 12-20 09:30–09:45 | $46,474.99 | $46,526.56 | +0.111% | UP |

## ETH

- Windows on record: 530 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 273 up / 257 down (52% up)
- Typical move last 24h: ±0.166%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-20 11:15–11:30 | $1,546.27 | $1,548.89 | +0.169% | UP |
| 12-20 11:00–11:15 | $1,546.85 | $1,546.27 | -0.037% | DOWN |
| 12-20 10:45–11:00 | $1,550.46 | $1,546.85 | -0.233% | DOWN |
| 12-20 10:30–10:45 | $1,549.30 | $1,550.46 | +0.075% | UP |
| 12-20 10:15–10:30 | $1,548.24 | $1,549.30 | +0.069% | UP |
| 12-20 10:00–10:15 | $1,549.03 | $1,548.24 | -0.051% | DOWN |
| 12-20 09:45–10:00 | $1,552.17 | $1,549.03 | -0.202% | DOWN |
| 12-20 09:30–09:45 | $1,550.65 | $1,552.17 | +0.098% | UP |

Updated 2026-12-20 11:33 UTC. Data: `data/kalshi/windows15.csv`.
