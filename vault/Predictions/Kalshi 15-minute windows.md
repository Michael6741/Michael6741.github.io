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

- Windows on record: 630 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 42 up (YES) / 54 down (NO)
- Last 7 days: 298 up / 332 down (47% up)
- Typical move last 24h: ±0.204%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-21 12:15–12:30 | $44,970.50 | $45,001.54 | +0.069% | UP |
| 12-21 12:00–12:15 | $45,119.09 | $44,970.50 | -0.329% | DOWN |
| 12-21 11:45–12:00 | $45,102.89 | $45,119.09 | +0.036% | UP |
| 12-21 11:30–11:45 | $45,071.05 | $45,102.89 | +0.071% | UP |
| 12-21 11:15–11:30 | $45,094.30 | $45,071.05 | -0.052% | DOWN |
| 12-21 11:00–11:15 | $45,112.02 | $45,094.30 | -0.039% | DOWN |
| 12-21 10:45–11:00 | $45,173.17 | $45,112.02 | -0.135% | DOWN |
| 12-21 10:30–10:45 | $45,149.94 | $45,173.17 | +0.051% | UP |

## ETH

- Windows on record: 630 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 325 up / 305 down (52% up)
- Typical move last 24h: ±0.225%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-21 12:15–12:30 | $1,489.25 | $1,491.63 | +0.160% | UP |
| 12-21 12:00–12:15 | $1,495.63 | $1,489.25 | -0.427% | DOWN |
| 12-21 11:45–12:00 | $1,493.41 | $1,495.63 | +0.149% | UP |
| 12-21 11:30–11:45 | $1,493.37 | $1,493.41 | +0.003% | UP |
| 12-21 11:15–11:30 | $1,487.88 | $1,493.37 | +0.369% | UP |
| 12-21 11:00–11:15 | $1,491.48 | $1,487.88 | -0.241% | DOWN |
| 12-21 10:45–11:00 | $1,491.83 | $1,491.48 | -0.024% | DOWN |
| 12-21 10:30–10:45 | $1,491.45 | $1,491.83 | +0.025% | UP |

Updated 2026-12-21 12:33 UTC. Data: `data/kalshi/windows15.csv`.
