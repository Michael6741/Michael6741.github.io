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

- Windows on record: 622 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 43 up (YES) / 53 down (NO)
- Last 7 days: 294 up / 328 down (47% up)
- Typical move last 24h: ±0.204%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-21 10:15–10:30 | $45,140.17 | $45,149.94 | +0.022% | UP |
| 12-21 10:00–10:15 | $45,288.03 | $45,140.17 | -0.327% | DOWN |
| 12-21 09:45–10:00 | $45,364.80 | $45,288.03 | -0.169% | DOWN |
| 12-21 09:30–09:45 | $45,286.60 | $45,364.80 | +0.173% | UP |
| 12-21 09:15–09:30 | $45,326.61 | $45,286.60 | -0.088% | DOWN |
| 12-21 09:00–09:15 | $45,325.80 | $45,326.61 | +0.002% | UP |
| 12-21 08:45–09:00 | $45,666.83 | $45,325.80 | -0.747% | DOWN |
| 12-21 08:30–08:45 | $45,512.12 | $45,666.83 | +0.340% | UP |

## ETH

- Windows on record: 622 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 320 up / 302 down (51% up)
- Typical move last 24h: ±0.220%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-21 10:15–10:30 | $1,492.04 | $1,491.45 | -0.040% | DOWN |
| 12-21 10:00–10:15 | $1,495.53 | $1,492.04 | -0.233% | DOWN |
| 12-21 09:45–10:00 | $1,496.77 | $1,495.53 | -0.083% | DOWN |
| 12-21 09:30–09:45 | $1,495.49 | $1,496.77 | +0.086% | UP |
| 12-21 09:15–09:30 | $1,495.11 | $1,495.49 | +0.025% | UP |
| 12-21 09:00–09:15 | $1,491.75 | $1,495.11 | +0.225% | UP |
| 12-21 08:45–09:00 | $1,506.16 | $1,491.75 | -0.957% | DOWN |
| 12-21 08:30–08:45 | $1,504.01 | $1,506.16 | +0.143% | UP |

Updated 2026-12-21 10:34 UTC. Data: `data/kalshi/windows15.csv`.
