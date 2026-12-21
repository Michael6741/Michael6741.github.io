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

- Windows on record: 614 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 42 up (YES) / 54 down (NO)
- Last 7 days: 290 up / 324 down (47% up)
- Typical move last 24h: ±0.197%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-21 08:15–08:30 | $45,686.39 | $45,512.12 | -0.381% | DOWN |
| 12-21 08:00–08:15 | $45,934.34 | $45,686.39 | -0.540% | DOWN |
| 12-21 07:45–08:00 | $45,952.43 | $45,934.34 | -0.039% | DOWN |
| 12-21 07:30–07:45 | $45,981.75 | $45,952.43 | -0.064% | DOWN |
| 12-21 07:15–07:30 | $45,793.70 | $45,981.75 | +0.411% | UP |
| 12-21 07:00–07:15 | $45,827.43 | $45,793.70 | -0.074% | DOWN |
| 12-21 06:45–07:00 | $45,851.90 | $45,827.43 | -0.053% | DOWN |
| 12-21 06:30–06:45 | $45,889.53 | $45,851.90 | -0.082% | DOWN |

## ETH

- Windows on record: 614 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 316 up / 298 down (51% up)
- Typical move last 24h: ±0.213%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-21 08:15–08:30 | $1,510.01 | $1,504.01 | -0.397% | DOWN |
| 12-21 08:00–08:15 | $1,522.68 | $1,510.01 | -0.832% | DOWN |
| 12-21 07:45–08:00 | $1,520.81 | $1,522.68 | +0.123% | UP |
| 12-21 07:30–07:45 | $1,519.88 | $1,520.81 | +0.061% | UP |
| 12-21 07:15–07:30 | $1,517.35 | $1,519.88 | +0.167% | UP |
| 12-21 07:00–07:15 | $1,517.73 | $1,517.35 | -0.025% | DOWN |
| 12-21 06:45–07:00 | $1,518.25 | $1,517.73 | -0.034% | DOWN |
| 12-21 06:30–06:45 | $1,518.98 | $1,518.25 | -0.048% | DOWN |

Updated 2026-12-21 08:33 UTC. Data: `data/kalshi/windows15.csv`.
