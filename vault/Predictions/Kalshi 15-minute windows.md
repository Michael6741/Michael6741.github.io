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

- Windows on record: 1362 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 351 up / 321 down (52% up)
- Typical move last 24h: ±0.172%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-29 05:15–05:30 | $49,129.03 | $49,103.26 | -0.052% | DOWN |
| 12-29 05:00–05:15 | $49,141.24 | $49,129.03 | -0.025% | DOWN |
| 12-29 04:45–05:00 | $49,162.05 | $49,141.24 | -0.042% | DOWN |
| 12-29 04:30–04:45 | $49,163.76 | $49,162.05 | -0.004% | DOWN |
| 12-29 04:15–04:30 | $49,176.11 | $49,163.76 | -0.025% | DOWN |
| 12-29 04:00–04:15 | $49,083.75 | $49,176.11 | +0.188% | UP |
| 12-29 03:45–04:00 | $49,141.13 | $49,083.75 | -0.117% | DOWN |
| 12-29 03:30–03:45 | $48,916.95 | $49,141.13 | +0.458% | UP |

## ETH

- Windows on record: 1362 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 359 up / 313 down (53% up)
- Typical move last 24h: ±0.189%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-29 05:15–05:30 | $1,580.69 | $1,581.01 | +0.020% | UP |
| 12-29 05:00–05:15 | $1,579.77 | $1,580.69 | +0.058% | UP |
| 12-29 04:45–05:00 | $1,580.86 | $1,579.77 | -0.069% | DOWN |
| 12-29 04:30–04:45 | $1,580.25 | $1,580.86 | +0.039% | UP |
| 12-29 04:15–04:30 | $1,580.76 | $1,580.25 | -0.032% | DOWN |
| 12-29 04:00–04:15 | $1,581.35 | $1,580.76 | -0.037% | DOWN |
| 12-29 03:45–04:00 | $1,584.37 | $1,581.35 | -0.191% | DOWN |
| 12-29 03:30–03:45 | $1,576.97 | $1,584.37 | +0.469% | UP |

Updated 2026-12-29 05:34 UTC. Data: `data/kalshi/windows15.csv`.
