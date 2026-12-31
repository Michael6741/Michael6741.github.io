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

- Windows on record: 1610 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 340 up / 332 down (51% up)
- Typical move last 24h: ±0.264%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-31 21:15–21:30 | $49,197.99 | $49,365.99 | +0.342% | UP |
| 12-31 21:00–21:15 | $49,189.14 | $49,197.99 | +0.018% | UP |
| 12-31 20:45–21:00 | $49,200.88 | $49,189.14 | -0.024% | DOWN |
| 12-31 20:30–20:45 | $49,255.09 | $49,200.88 | -0.110% | DOWN |
| 12-31 20:15–20:30 | $49,192.88 | $49,255.09 | +0.127% | UP |
| 12-31 20:00–20:15 | $49,273.48 | $49,192.88 | -0.164% | DOWN |
| 12-31 19:45–20:00 | $49,266.75 | $49,273.48 | +0.014% | UP |
| 12-31 19:30–19:45 | $49,174.39 | $49,266.75 | +0.188% | UP |

## ETH

- Windows on record: 1610 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 346 up / 326 down (51% up)
- Typical move last 24h: ±0.252%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-31 21:15–21:30 | $1,586.43 | $1,594.57 | +0.513% | UP |
| 12-31 21:00–21:15 | $1,584.36 | $1,586.43 | +0.131% | UP |
| 12-31 20:45–21:00 | $1,584.17 | $1,584.36 | +0.012% | UP |
| 12-31 20:30–20:45 | $1,586.29 | $1,584.17 | -0.134% | DOWN |
| 12-31 20:15–20:30 | $1,586.42 | $1,586.29 | -0.008% | DOWN |
| 12-31 20:00–20:15 | $1,589.52 | $1,586.42 | -0.195% | DOWN |
| 12-31 19:45–20:00 | $1,587.36 | $1,589.52 | +0.136% | UP |
| 12-31 19:30–19:45 | $1,581.07 | $1,587.36 | +0.398% | UP |

Updated 2026-12-31 21:34 UTC. Data: `data/kalshi/windows15.csv`.
