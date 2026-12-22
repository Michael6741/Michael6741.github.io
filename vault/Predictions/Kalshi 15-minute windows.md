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

- Windows on record: 764 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 56 up (YES) / 40 down (NO)
- Last 7 days: 332 up / 340 down (49% up)
- Typical move last 24h: ±0.257%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-22 21:45–22:00 | $47,655.11 | $47,946.57 | +0.612% | UP |
| 12-22 21:30–21:45 | $47,726.47 | $47,655.11 | -0.149% | DOWN |
| 12-22 21:15–21:30 | $47,443.20 | $47,726.47 | +0.597% | UP |
| 12-22 21:00–21:15 | $46,958.36 | $47,443.20 | +1.032% | UP |
| 12-22 20:45–21:00 | $46,698.44 | $46,958.36 | +0.557% | UP |
| 12-22 20:30–20:45 | $46,488.78 | $46,698.44 | +0.451% | UP |
| 12-22 20:15–20:30 | $45,402.11 | $46,488.78 | +2.393% | UP |
| 12-22 20:00–20:15 | $45,389.95 | $45,402.11 | +0.027% | UP |

## ETH

- Windows on record: 764 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 54 up (YES) / 42 down (NO)
- Last 7 days: 354 up / 318 down (53% up)
- Typical move last 24h: ±0.284%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-22 21:45–22:00 | $1,539.71 | $1,548.12 | +0.546% | UP |
| 12-22 21:30–21:45 | $1,534.53 | $1,539.71 | +0.338% | UP |
| 12-22 21:15–21:30 | $1,532.11 | $1,534.53 | +0.158% | UP |
| 12-22 21:00–21:15 | $1,521.74 | $1,532.11 | +0.681% | UP |
| 12-22 20:45–21:00 | $1,516.75 | $1,521.74 | +0.329% | UP |
| 12-22 20:30–20:45 | $1,503.09 | $1,516.75 | +0.909% | UP |
| 12-22 20:15–20:30 | $1,479.04 | $1,503.09 | +1.626% | UP |
| 12-22 20:00–20:15 | $1,481.26 | $1,479.04 | -0.150% | DOWN |

Updated 2026-12-22 22:02 UTC. Data: `data/kalshi/windows15.csv`.
