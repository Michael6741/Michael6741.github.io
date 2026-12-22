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

- Windows on record: 758 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 55 up (YES) / 41 down (NO)
- Last 7 days: 330 up / 342 down (49% up)
- Typical move last 24h: ±0.233%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-22 20:15–20:30 | $45,402.11 | $46,488.78 | +2.393% | UP |
| 12-22 20:00–20:15 | $45,389.95 | $45,402.11 | +0.027% | UP |
| 12-22 19:45–20:00 | $45,250.63 | $45,389.95 | +0.308% | UP |
| 12-22 19:30–19:45 | $45,234.48 | $45,250.63 | +0.036% | UP |
| 12-22 19:15–19:30 | $45,153.99 | $45,234.48 | +0.178% | UP |
| 12-22 19:00–19:15 | $45,242.33 | $45,153.99 | -0.195% | DOWN |
| 12-22 18:45–19:00 | $45,233.87 | $45,242.33 | +0.019% | UP |
| 12-22 18:30–18:45 | $45,123.84 | $45,233.87 | +0.244% | UP |

## ETH

- Windows on record: 758 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 52 up (YES) / 44 down (NO)
- Last 7 days: 350 up / 322 down (52% up)
- Typical move last 24h: ±0.265%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-22 20:15–20:30 | $1,479.04 | $1,503.09 | +1.626% | UP |
| 12-22 20:00–20:15 | $1,481.26 | $1,479.04 | -0.150% | DOWN |
| 12-22 19:45–20:00 | $1,476.73 | $1,481.26 | +0.307% | UP |
| 12-22 19:30–19:45 | $1,473.90 | $1,476.73 | +0.192% | UP |
| 12-22 19:15–19:30 | $1,470.45 | $1,473.90 | +0.235% | UP |
| 12-22 19:00–19:15 | $1,473.57 | $1,470.45 | -0.212% | DOWN |
| 12-22 18:45–19:00 | $1,470.86 | $1,473.57 | +0.184% | UP |
| 12-22 18:30–18:45 | $1,465.38 | $1,470.86 | +0.374% | UP |

Updated 2026-12-22 20:33 UTC. Data: `data/kalshi/windows15.csv`.
