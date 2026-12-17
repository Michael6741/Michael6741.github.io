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

- Windows on record: 234 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 109 up / 125 down (47% up)
- Typical move last 24h: ±0.265%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-17 07:15–07:30 | $45,079.54 | $45,199.64 | +0.266% | UP |
| 12-17 07:00–07:15 | $45,048.30 | $45,079.54 | +0.069% | UP |
| 12-17 06:45–07:00 | $45,093.18 | $45,048.30 | -0.100% | DOWN |
| 12-17 06:30–06:45 | $44,966.03 | $45,093.18 | +0.283% | UP |
| 12-17 06:15–06:30 | $45,026.71 | $44,966.03 | -0.135% | DOWN |
| 12-17 06:00–06:15 | $45,042.84 | $45,026.71 | -0.036% | DOWN |
| 12-17 05:45–06:00 | $45,035.42 | $45,042.84 | +0.017% | UP |
| 12-17 05:30–05:45 | $45,055.84 | $45,035.42 | -0.045% | DOWN |

## ETH

- Windows on record: 234 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 53 up (YES) / 43 down (NO)
- Last 7 days: 119 up / 115 down (51% up)
- Typical move last 24h: ±0.265%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-17 07:15–07:30 | $1,405.09 | $1,407.21 | +0.151% | UP |
| 12-17 07:00–07:15 | $1,404.53 | $1,405.09 | +0.040% | UP |
| 12-17 06:45–07:00 | $1,404.11 | $1,404.53 | +0.030% | UP |
| 12-17 06:30–06:45 | $1,401.64 | $1,404.11 | +0.176% | UP |
| 12-17 06:15–06:30 | $1,402.20 | $1,401.64 | -0.040% | DOWN |
| 12-17 06:00–06:15 | $1,401.43 | $1,402.20 | +0.055% | UP |
| 12-17 05:45–06:00 | $1,403.19 | $1,401.43 | -0.125% | DOWN |
| 12-17 05:30–05:45 | $1,400.97 | $1,403.19 | +0.159% | UP |

Updated 2026-12-17 07:33 UTC. Data: `data/kalshi/windows15.csv`.
