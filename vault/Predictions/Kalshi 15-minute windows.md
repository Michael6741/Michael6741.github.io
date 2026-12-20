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

- Windows on record: 578 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 46 up (YES) / 50 down (NO)
- Last 7 days: 277 up / 301 down (48% up)
- Typical move last 24h: ±0.176%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-20 23:15–23:30 | $46,235.13 | $46,320.42 | +0.184% | UP |
| 12-20 23:00–23:15 | $45,921.00 | $46,235.13 | +0.684% | UP |
| 12-20 22:45–23:00 | $46,106.64 | $45,921.00 | -0.403% | DOWN |
| 12-20 22:30–22:45 | $46,239.26 | $46,106.64 | -0.287% | DOWN |
| 12-20 22:15–22:30 | $46,395.85 | $46,239.26 | -0.338% | DOWN |
| 12-20 22:00–22:15 | $46,368.26 | $46,395.85 | +0.059% | UP |
| 12-20 21:45–22:00 | $46,289.33 | $46,368.26 | +0.171% | UP |
| 12-20 21:30–21:45 | $46,617.54 | $46,289.33 | -0.704% | DOWN |

## ETH

- Windows on record: 578 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 52 up (YES) / 44 down (NO)
- Last 7 days: 300 up / 278 down (52% up)
- Typical move last 24h: ±0.196%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-20 23:15–23:30 | $1,535.15 | $1,536.62 | +0.096% | UP |
| 12-20 23:00–23:15 | $1,523.52 | $1,535.15 | +0.763% | UP |
| 12-20 22:45–23:00 | $1,526.70 | $1,523.52 | -0.208% | DOWN |
| 12-20 22:30–22:45 | $1,531.56 | $1,526.70 | -0.317% | DOWN |
| 12-20 22:15–22:30 | $1,538.20 | $1,531.56 | -0.432% | DOWN |
| 12-20 22:00–22:15 | $1,536.30 | $1,538.20 | +0.124% | UP |
| 12-20 21:45–22:00 | $1,535.63 | $1,536.30 | +0.044% | UP |
| 12-20 21:30–21:45 | $1,548.36 | $1,535.63 | -0.822% | DOWN |

Updated 2026-12-20 23:33 UTC. Data: `data/kalshi/windows15.csv`.
