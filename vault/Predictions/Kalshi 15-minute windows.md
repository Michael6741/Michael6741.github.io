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

- Windows on record: 342 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 42 up (YES) / 54 down (NO)
- Last 7 days: 158 up / 184 down (46% up)
- Typical move last 24h: ±0.251%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-18 12:15–12:30 | $44,522.05 | $44,509.25 | -0.029% | DOWN |
| 12-18 12:00–12:15 | $44,468.69 | $44,522.05 | +0.120% | UP |
| 12-18 11:45–12:00 | $44,424.42 | $44,468.69 | +0.100% | UP |
| 12-18 11:30–11:45 | $44,452.01 | $44,424.42 | -0.062% | DOWN |
| 12-18 11:15–11:30 | $44,549.82 | $44,452.01 | -0.220% | DOWN |
| 12-18 11:00–11:15 | $44,579.79 | $44,549.82 | -0.067% | DOWN |
| 12-18 10:45–11:00 | $44,428.78 | $44,579.79 | +0.340% | UP |
| 12-18 10:30–10:45 | $44,220.43 | $44,428.78 | +0.471% | UP |

## ETH

- Windows on record: 342 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 46 up (YES) / 50 down (NO)
- Last 7 days: 174 up / 168 down (51% up)
- Typical move last 24h: ±0.268%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-18 12:15–12:30 | $1,440.17 | $1,438.58 | -0.110% | DOWN |
| 12-18 12:00–12:15 | $1,438.63 | $1,440.17 | +0.107% | UP |
| 12-18 11:45–12:00 | $1,440.30 | $1,438.63 | -0.116% | DOWN |
| 12-18 11:30–11:45 | $1,439.87 | $1,440.30 | +0.030% | UP |
| 12-18 11:15–11:30 | $1,439.84 | $1,439.87 | +0.002% | UP |
| 12-18 11:00–11:15 | $1,439.49 | $1,439.84 | +0.024% | UP |
| 12-18 10:45–11:00 | $1,431.67 | $1,439.49 | +0.546% | UP |
| 12-18 10:30–10:45 | $1,423.95 | $1,431.67 | +0.542% | UP |

Updated 2026-12-18 12:33 UTC. Data: `data/kalshi/windows15.csv`.
