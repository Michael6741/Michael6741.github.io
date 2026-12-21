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

- Windows on record: 598 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 45 up (YES) / 51 down (NO)
- Last 7 days: 285 up / 313 down (48% up)
- Typical move last 24h: ±0.188%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-21 04:15–04:30 | $45,444.97 | $45,568.11 | +0.271% | UP |
| 12-21 04:00–04:15 | $45,547.29 | $45,444.97 | -0.225% | DOWN |
| 12-21 03:45–04:00 | $45,553.65 | $45,547.29 | -0.014% | DOWN |
| 12-21 03:30–03:45 | $45,691.14 | $45,553.65 | -0.301% | DOWN |
| 12-21 03:15–03:30 | $45,722.34 | $45,691.14 | -0.068% | DOWN |
| 12-21 03:00–03:15 | $45,600.81 | $45,722.34 | +0.267% | UP |
| 12-21 02:45–03:00 | $45,810.52 | $45,600.81 | -0.458% | DOWN |
| 12-21 02:30–02:45 | $45,998.44 | $45,810.52 | -0.408% | DOWN |

## ETH

- Windows on record: 598 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 308 up / 290 down (52% up)
- Typical move last 24h: ±0.208%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-21 04:15–04:30 | $1,503.14 | $1,507.24 | +0.273% | UP |
| 12-21 04:00–04:15 | $1,503.51 | $1,503.14 | -0.025% | DOWN |
| 12-21 03:45–04:00 | $1,503.43 | $1,503.51 | +0.005% | UP |
| 12-21 03:30–03:45 | $1,506.50 | $1,503.43 | -0.204% | DOWN |
| 12-21 03:15–03:30 | $1,506.38 | $1,506.50 | +0.008% | UP |
| 12-21 03:00–03:15 | $1,496.92 | $1,506.38 | +0.632% | UP |
| 12-21 02:45–03:00 | $1,504.62 | $1,496.92 | -0.512% | DOWN |
| 12-21 02:30–02:45 | $1,512.40 | $1,504.62 | -0.514% | DOWN |

Updated 2026-12-21 04:34 UTC. Data: `data/kalshi/windows15.csv`.
