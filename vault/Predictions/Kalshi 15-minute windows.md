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

- Windows on record: 1614 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 47 up (YES) / 49 down (NO)
- Last 7 days: 340 up / 332 down (51% up)
- Typical move last 24h: ±0.267%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-31 22:15–22:30 | $49,559.01 | $49,521.32 | -0.076% | DOWN |
| 12-31 22:00–22:15 | $49,353.75 | $49,559.01 | +0.416% | UP |
| 12-31 21:45–22:00 | $49,382.56 | $49,353.75 | -0.058% | DOWN |
| 12-31 21:30–21:45 | $49,365.99 | $49,382.56 | +0.034% | UP |
| 12-31 21:15–21:30 | $49,197.99 | $49,365.99 | +0.342% | UP |
| 12-31 21:00–21:15 | $49,189.14 | $49,197.99 | +0.018% | UP |
| 12-31 20:45–21:00 | $49,200.88 | $49,189.14 | -0.024% | DOWN |
| 12-31 20:30–20:45 | $49,255.09 | $49,200.88 | -0.110% | DOWN |

## ETH

- Windows on record: 1614 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 348 up / 324 down (52% up)
- Typical move last 24h: ±0.255%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-31 22:15–22:30 | $1,603.23 | $1,603.27 | +0.003% | UP |
| 12-31 22:00–22:15 | $1,594.22 | $1,603.23 | +0.565% | UP |
| 12-31 21:45–22:00 | $1,596.64 | $1,594.22 | -0.152% | DOWN |
| 12-31 21:30–21:45 | $1,594.57 | $1,596.64 | +0.130% | UP |
| 12-31 21:15–21:30 | $1,586.43 | $1,594.57 | +0.513% | UP |
| 12-31 21:00–21:15 | $1,584.36 | $1,586.43 | +0.131% | UP |
| 12-31 20:45–21:00 | $1,584.17 | $1,584.36 | +0.012% | UP |
| 12-31 20:30–20:45 | $1,586.29 | $1,584.17 | -0.134% | DOWN |

Updated 2026-12-31 22:33 UTC. Data: `data/kalshi/windows15.csv`.
