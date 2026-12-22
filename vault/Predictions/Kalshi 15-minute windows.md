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

- Windows on record: 762 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 56 up (YES) / 40 down (NO)
- Last 7 days: 331 up / 341 down (49% up)
- Typical move last 24h: ±0.251%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-22 21:15–21:30 | $47,443.20 | $47,726.47 | +0.597% | UP |
| 12-22 21:00–21:15 | $46,958.36 | $47,443.20 | +1.032% | UP |
| 12-22 20:45–21:00 | $46,698.44 | $46,958.36 | +0.557% | UP |
| 12-22 20:30–20:45 | $46,488.78 | $46,698.44 | +0.451% | UP |
| 12-22 20:15–20:30 | $45,402.11 | $46,488.78 | +2.393% | UP |
| 12-22 20:00–20:15 | $45,389.95 | $45,402.11 | +0.027% | UP |
| 12-22 19:45–20:00 | $45,250.63 | $45,389.95 | +0.308% | UP |
| 12-22 19:30–19:45 | $45,234.48 | $45,250.63 | +0.036% | UP |

## ETH

- Windows on record: 762 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 53 up (YES) / 43 down (NO)
- Last 7 days: 352 up / 320 down (52% up)
- Typical move last 24h: ±0.277%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-22 21:15–21:30 | $1,532.11 | $1,534.53 | +0.158% | UP |
| 12-22 21:00–21:15 | $1,521.74 | $1,532.11 | +0.681% | UP |
| 12-22 20:45–21:00 | $1,516.75 | $1,521.74 | +0.329% | UP |
| 12-22 20:30–20:45 | $1,503.09 | $1,516.75 | +0.909% | UP |
| 12-22 20:15–20:30 | $1,479.04 | $1,503.09 | +1.626% | UP |
| 12-22 20:00–20:15 | $1,481.26 | $1,479.04 | -0.150% | DOWN |
| 12-22 19:45–20:00 | $1,476.73 | $1,481.26 | +0.307% | UP |
| 12-22 19:30–19:45 | $1,473.90 | $1,476.73 | +0.192% | UP |

Updated 2026-12-22 21:34 UTC. Data: `data/kalshi/windows15.csv`.
