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

- Windows on record: 558 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 268 up / 290 down (48% up)
- Typical move last 24h: ±0.161%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-20 18:15–18:30 | $46,741.91 | $46,713.81 | -0.060% | DOWN |
| 12-20 18:00–18:15 | $46,679.35 | $46,741.91 | +0.134% | UP |
| 12-20 17:45–18:00 | $46,781.22 | $46,679.35 | -0.218% | DOWN |
| 12-20 17:30–17:45 | $46,794.71 | $46,781.22 | -0.029% | DOWN |
| 12-20 17:15–17:30 | $46,787.98 | $46,794.71 | +0.014% | UP |
| 12-20 17:00–17:15 | $46,709.97 | $46,787.98 | +0.167% | UP |
| 12-20 16:45–17:00 | $46,528.19 | $46,709.97 | +0.391% | UP |
| 12-20 16:30–16:45 | $46,485.14 | $46,528.19 | +0.093% | UP |

## ETH

- Windows on record: 558 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 55 up (YES) / 41 down (NO)
- Last 7 days: 289 up / 269 down (52% up)
- Typical move last 24h: ±0.184%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-20 18:15–18:30 | $1,543.92 | $1,543.33 | -0.038% | DOWN |
| 12-20 18:00–18:15 | $1,546.91 | $1,543.92 | -0.193% | DOWN |
| 12-20 17:45–18:00 | $1,549.59 | $1,546.91 | -0.173% | DOWN |
| 12-20 17:30–17:45 | $1,549.34 | $1,549.59 | +0.016% | UP |
| 12-20 17:15–17:30 | $1,546.06 | $1,549.34 | +0.212% | UP |
| 12-20 17:00–17:15 | $1,542.49 | $1,546.06 | +0.231% | UP |
| 12-20 16:45–17:00 | $1,539.35 | $1,542.49 | +0.204% | UP |
| 12-20 16:30–16:45 | $1,538.49 | $1,539.35 | +0.056% | UP |

Updated 2026-12-20 18:33 UTC. Data: `data/kalshi/windows15.csv`.
