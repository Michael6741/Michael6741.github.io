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

- Windows on record: 846 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 53 up (YES) / 43 down (NO)
- Last 7 days: 339 up / 333 down (50% up)
- Typical move last 24h: ±0.280%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-23 18:15–18:30 | $46,831.52 | $46,901.38 | +0.149% | UP |
| 12-23 18:00–18:15 | $46,851.38 | $46,831.52 | -0.042% | DOWN |
| 12-23 17:45–18:00 | $46,958.01 | $46,851.38 | -0.227% | DOWN |
| 12-23 17:30–17:45 | $46,845.80 | $46,958.01 | +0.239% | UP |
| 12-23 17:15–17:30 | $46,789.66 | $46,845.80 | +0.120% | UP |
| 12-23 17:00–17:15 | $46,708.93 | $46,789.66 | +0.173% | UP |
| 12-23 16:45–17:00 | $46,757.10 | $46,708.93 | -0.103% | DOWN |
| 12-23 16:30–16:45 | $46,788.11 | $46,757.10 | -0.066% | DOWN |

## ETH

- Windows on record: 846 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 54 up (YES) / 42 down (NO)
- Last 7 days: 358 up / 314 down (53% up)
- Typical move last 24h: ±0.276%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-23 18:15–18:30 | $1,511.33 | $1,510.22 | -0.073% | DOWN |
| 12-23 18:00–18:15 | $1,511.29 | $1,511.33 | +0.003% | UP |
| 12-23 17:45–18:00 | $1,513.79 | $1,511.29 | -0.165% | DOWN |
| 12-23 17:30–17:45 | $1,506.32 | $1,513.79 | +0.496% | UP |
| 12-23 17:15–17:30 | $1,503.84 | $1,506.32 | +0.165% | UP |
| 12-23 17:00–17:15 | $1,500.94 | $1,503.84 | +0.193% | UP |
| 12-23 16:45–17:00 | $1,502.81 | $1,500.94 | -0.124% | DOWN |
| 12-23 16:30–16:45 | $1,501.47 | $1,502.81 | +0.089% | UP |

Updated 2026-12-23 18:34 UTC. Data: `data/kalshi/windows15.csv`.
