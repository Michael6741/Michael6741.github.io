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

- Windows on record: 230 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 46 up (YES) / 50 down (NO)
- Last 7 days: 106 up / 124 down (46% up)
- Typical move last 24h: ±0.273%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-17 06:15–06:30 | $45,026.71 | $44,966.03 | -0.135% | DOWN |
| 12-17 06:00–06:15 | $45,042.84 | $45,026.71 | -0.036% | DOWN |
| 12-17 05:45–06:00 | $45,035.42 | $45,042.84 | +0.017% | UP |
| 12-17 05:30–05:45 | $45,055.84 | $45,035.42 | -0.045% | DOWN |
| 12-17 05:15–05:30 | $44,960.84 | $45,055.84 | +0.211% | UP |
| 12-17 05:00–05:15 | $44,967.85 | $44,960.84 | -0.016% | DOWN |
| 12-17 04:45–05:00 | $45,069.51 | $44,967.85 | -0.226% | DOWN |
| 12-17 04:30–04:45 | $44,998.16 | $45,069.51 | +0.159% | UP |

## ETH

- Windows on record: 230 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 115 up / 115 down (50% up)
- Typical move last 24h: ±0.274%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-17 06:15–06:30 | $1,402.20 | $1,401.64 | -0.040% | DOWN |
| 12-17 06:00–06:15 | $1,401.43 | $1,402.20 | +0.055% | UP |
| 12-17 05:45–06:00 | $1,403.19 | $1,401.43 | -0.125% | DOWN |
| 12-17 05:30–05:45 | $1,400.97 | $1,403.19 | +0.159% | UP |
| 12-17 05:15–05:30 | $1,394.81 | $1,400.97 | +0.442% | UP |
| 12-17 05:00–05:15 | $1,395.30 | $1,394.81 | -0.035% | DOWN |
| 12-17 04:45–05:00 | $1,397.90 | $1,395.30 | -0.186% | DOWN |
| 12-17 04:30–04:45 | $1,396.09 | $1,397.90 | +0.130% | UP |

Updated 2026-12-17 06:33 UTC. Data: `data/kalshi/windows15.csv`.
