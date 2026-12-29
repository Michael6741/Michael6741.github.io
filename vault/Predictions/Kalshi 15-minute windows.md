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

- Windows on record: 1366 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 47 up (YES) / 49 down (NO)
- Last 7 days: 350 up / 322 down (52% up)
- Typical move last 24h: ±0.175%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-29 06:15–06:30 | $48,976.78 | $48,911.40 | -0.134% | DOWN |
| 12-29 06:00–06:15 | $48,975.58 | $48,976.78 | +0.003% | UP |
| 12-29 05:45–06:00 | $49,131.29 | $48,975.58 | -0.317% | DOWN |
| 12-29 05:30–05:45 | $49,103.26 | $49,131.29 | +0.057% | UP |
| 12-29 05:15–05:30 | $49,129.03 | $49,103.26 | -0.052% | DOWN |
| 12-29 05:00–05:15 | $49,141.24 | $49,129.03 | -0.025% | DOWN |
| 12-29 04:45–05:00 | $49,162.05 | $49,141.24 | -0.042% | DOWN |
| 12-29 04:30–04:45 | $49,163.76 | $49,162.05 | -0.004% | DOWN |

## ETH

- Windows on record: 1366 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 358 up / 314 down (53% up)
- Typical move last 24h: ±0.192%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-29 06:15–06:30 | $1,573.58 | $1,572.32 | -0.080% | DOWN |
| 12-29 06:00–06:15 | $1,575.19 | $1,573.58 | -0.102% | DOWN |
| 12-29 05:45–06:00 | $1,580.93 | $1,575.19 | -0.363% | DOWN |
| 12-29 05:30–05:45 | $1,581.01 | $1,580.93 | -0.005% | DOWN |
| 12-29 05:15–05:30 | $1,580.69 | $1,581.01 | +0.020% | UP |
| 12-29 05:00–05:15 | $1,579.77 | $1,580.69 | +0.058% | UP |
| 12-29 04:45–05:00 | $1,580.86 | $1,579.77 | -0.069% | DOWN |
| 12-29 04:30–04:45 | $1,580.25 | $1,580.86 | +0.039% | UP |

Updated 2026-12-29 06:34 UTC. Data: `data/kalshi/windows15.csv`.
