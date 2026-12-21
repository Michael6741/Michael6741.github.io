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

- Windows on record: 610 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 45 up (YES) / 51 down (NO)
- Last 7 days: 290 up / 320 down (48% up)
- Typical move last 24h: ±0.191%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-21 07:15–07:30 | $45,793.70 | $45,981.75 | +0.411% | UP |
| 12-21 07:00–07:15 | $45,827.43 | $45,793.70 | -0.074% | DOWN |
| 12-21 06:45–07:00 | $45,851.90 | $45,827.43 | -0.053% | DOWN |
| 12-21 06:30–06:45 | $45,889.53 | $45,851.90 | -0.082% | DOWN |
| 12-21 06:15–06:30 | $45,683.10 | $45,889.53 | +0.452% | UP |
| 12-21 06:00–06:15 | $45,714.21 | $45,683.10 | -0.068% | DOWN |
| 12-21 05:45–06:00 | $45,567.83 | $45,714.21 | +0.321% | UP |
| 12-21 05:30–05:45 | $45,571.93 | $45,567.83 | -0.009% | DOWN |

## ETH

- Windows on record: 610 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 314 up / 296 down (51% up)
- Typical move last 24h: ±0.205%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-21 07:15–07:30 | $1,517.35 | $1,519.88 | +0.167% | UP |
| 12-21 07:00–07:15 | $1,517.73 | $1,517.35 | -0.025% | DOWN |
| 12-21 06:45–07:00 | $1,518.25 | $1,517.73 | -0.034% | DOWN |
| 12-21 06:30–06:45 | $1,518.98 | $1,518.25 | -0.048% | DOWN |
| 12-21 06:15–06:30 | $1,511.19 | $1,518.98 | +0.515% | UP |
| 12-21 06:00–06:15 | $1,512.80 | $1,511.19 | -0.106% | DOWN |
| 12-21 05:45–06:00 | $1,507.59 | $1,512.80 | +0.346% | UP |
| 12-21 05:30–05:45 | $1,506.72 | $1,507.59 | +0.058% | UP |

Updated 2026-12-21 07:33 UTC. Data: `data/kalshi/windows15.csv`.
