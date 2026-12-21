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

- Windows on record: 626 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 41 up (YES) / 55 down (NO)
- Last 7 days: 295 up / 331 down (47% up)
- Typical move last 24h: ±0.203%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-21 11:15–11:30 | $45,094.30 | $45,071.05 | -0.052% | DOWN |
| 12-21 11:00–11:15 | $45,112.02 | $45,094.30 | -0.039% | DOWN |
| 12-21 10:45–11:00 | $45,173.17 | $45,112.02 | -0.135% | DOWN |
| 12-21 10:30–10:45 | $45,149.94 | $45,173.17 | +0.051% | UP |
| 12-21 10:15–10:30 | $45,140.17 | $45,149.94 | +0.022% | UP |
| 12-21 10:00–10:15 | $45,288.03 | $45,140.17 | -0.327% | DOWN |
| 12-21 09:45–10:00 | $45,364.80 | $45,288.03 | -0.169% | DOWN |
| 12-21 09:30–09:45 | $45,286.60 | $45,364.80 | +0.173% | UP |

## ETH

- Windows on record: 626 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 322 up / 304 down (51% up)
- Typical move last 24h: ±0.222%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-21 11:15–11:30 | $1,487.88 | $1,493.37 | +0.369% | UP |
| 12-21 11:00–11:15 | $1,491.48 | $1,487.88 | -0.241% | DOWN |
| 12-21 10:45–11:00 | $1,491.83 | $1,491.48 | -0.024% | DOWN |
| 12-21 10:30–10:45 | $1,491.45 | $1,491.83 | +0.025% | UP |
| 12-21 10:15–10:30 | $1,492.04 | $1,491.45 | -0.040% | DOWN |
| 12-21 10:00–10:15 | $1,495.53 | $1,492.04 | -0.233% | DOWN |
| 12-21 09:45–10:00 | $1,496.77 | $1,495.53 | -0.083% | DOWN |
| 12-21 09:30–09:45 | $1,495.49 | $1,496.77 | +0.086% | UP |

Updated 2026-12-21 11:33 UTC. Data: `data/kalshi/windows15.csv`.
