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

- Windows on record: 338 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 42 up (YES) / 54 down (NO)
- Last 7 days: 156 up / 182 down (46% up)
- Typical move last 24h: ±0.253%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-18 11:15–11:30 | $44,549.82 | $44,452.01 | -0.220% | DOWN |
| 12-18 11:00–11:15 | $44,579.79 | $44,549.82 | -0.067% | DOWN |
| 12-18 10:45–11:00 | $44,428.78 | $44,579.79 | +0.340% | UP |
| 12-18 10:30–10:45 | $44,220.43 | $44,428.78 | +0.471% | UP |
| 12-18 10:15–10:30 | $44,237.65 | $44,220.43 | -0.039% | DOWN |
| 12-18 10:00–10:15 | $44,383.63 | $44,237.65 | -0.329% | DOWN |
| 12-18 09:45–10:00 | $44,524.12 | $44,383.63 | -0.316% | DOWN |
| 12-18 09:30–09:45 | $44,617.27 | $44,524.12 | -0.209% | DOWN |

## ETH

- Windows on record: 338 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 47 up (YES) / 49 down (NO)
- Last 7 days: 172 up / 166 down (51% up)
- Typical move last 24h: ±0.274%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-18 11:15–11:30 | $1,439.84 | $1,439.87 | +0.002% | UP |
| 12-18 11:00–11:15 | $1,439.49 | $1,439.84 | +0.024% | UP |
| 12-18 10:45–11:00 | $1,431.67 | $1,439.49 | +0.546% | UP |
| 12-18 10:30–10:45 | $1,423.95 | $1,431.67 | +0.542% | UP |
| 12-18 10:15–10:30 | $1,423.39 | $1,423.95 | +0.039% | UP |
| 12-18 10:00–10:15 | $1,426.74 | $1,423.39 | -0.235% | DOWN |
| 12-18 09:45–10:00 | $1,430.05 | $1,426.74 | -0.232% | DOWN |
| 12-18 09:30–09:45 | $1,432.00 | $1,430.05 | -0.136% | DOWN |

Updated 2026-12-18 11:34 UTC. Data: `data/kalshi/windows15.csv`.
