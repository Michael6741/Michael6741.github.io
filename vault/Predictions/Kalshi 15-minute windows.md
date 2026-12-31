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

- Windows on record: 1606 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 340 up / 332 down (51% up)
- Typical move last 24h: ±0.264%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-31 20:15–20:30 | $49,192.88 | $49,255.09 | +0.127% | UP |
| 12-31 20:00–20:15 | $49,273.48 | $49,192.88 | -0.164% | DOWN |
| 12-31 19:45–20:00 | $49,266.75 | $49,273.48 | +0.014% | UP |
| 12-31 19:30–19:45 | $49,174.39 | $49,266.75 | +0.188% | UP |
| 12-31 19:15–19:30 | $49,099.79 | $49,174.39 | +0.152% | UP |
| 12-31 19:00–19:15 | $49,080.15 | $49,099.79 | +0.040% | UP |
| 12-31 18:45–19:00 | $49,074.52 | $49,080.15 | +0.011% | UP |
| 12-31 18:30–18:45 | $49,048.94 | $49,074.52 | +0.052% | UP |

## ETH

- Windows on record: 1606 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 345 up / 327 down (51% up)
- Typical move last 24h: ±0.252%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-31 20:15–20:30 | $1,586.42 | $1,586.29 | -0.008% | DOWN |
| 12-31 20:00–20:15 | $1,589.52 | $1,586.42 | -0.195% | DOWN |
| 12-31 19:45–20:00 | $1,587.36 | $1,589.52 | +0.136% | UP |
| 12-31 19:30–19:45 | $1,581.07 | $1,587.36 | +0.398% | UP |
| 12-31 19:15–19:30 | $1,579.43 | $1,581.07 | +0.104% | UP |
| 12-31 19:00–19:15 | $1,579.83 | $1,579.43 | -0.025% | DOWN |
| 12-31 18:45–19:00 | $1,580.15 | $1,579.83 | -0.020% | DOWN |
| 12-31 18:30–18:45 | $1,579.27 | $1,580.15 | +0.056% | UP |

Updated 2026-12-31 20:33 UTC. Data: `data/kalshi/windows15.csv`.
