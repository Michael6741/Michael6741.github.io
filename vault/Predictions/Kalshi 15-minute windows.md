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

- Windows on record: 602 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 46 up (YES) / 50 down (NO)
- Last 7 days: 287 up / 315 down (48% up)
- Typical move last 24h: ±0.188%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-21 05:15–05:30 | $45,614.64 | $45,571.93 | -0.094% | DOWN |
| 12-21 05:00–05:15 | $45,643.95 | $45,614.64 | -0.064% | DOWN |
| 12-21 04:45–05:00 | $45,608.79 | $45,643.95 | +0.077% | UP |
| 12-21 04:30–04:45 | $45,568.11 | $45,608.79 | +0.089% | UP |
| 12-21 04:15–04:30 | $45,444.97 | $45,568.11 | +0.271% | UP |
| 12-21 04:00–04:15 | $45,547.29 | $45,444.97 | -0.225% | DOWN |
| 12-21 03:45–04:00 | $45,553.65 | $45,547.29 | -0.014% | DOWN |
| 12-21 03:30–03:45 | $45,691.14 | $45,553.65 | -0.301% | DOWN |

## ETH

- Windows on record: 602 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 310 up / 292 down (51% up)
- Typical move last 24h: ±0.207%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-21 05:15–05:30 | $1,506.33 | $1,506.72 | +0.026% | UP |
| 12-21 05:00–05:15 | $1,508.64 | $1,506.33 | -0.153% | DOWN |
| 12-21 04:45–05:00 | $1,506.55 | $1,508.64 | +0.139% | UP |
| 12-21 04:30–04:45 | $1,507.24 | $1,506.55 | -0.046% | DOWN |
| 12-21 04:15–04:30 | $1,503.14 | $1,507.24 | +0.273% | UP |
| 12-21 04:00–04:15 | $1,503.51 | $1,503.14 | -0.025% | DOWN |
| 12-21 03:45–04:00 | $1,503.43 | $1,503.51 | +0.005% | UP |
| 12-21 03:30–03:45 | $1,506.50 | $1,503.43 | -0.204% | DOWN |

Updated 2026-12-21 05:34 UTC. Data: `data/kalshi/windows15.csv`.
