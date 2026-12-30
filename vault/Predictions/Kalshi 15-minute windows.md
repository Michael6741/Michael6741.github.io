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

- Windows on record: 1482 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 52 up (YES) / 44 down (NO)
- Last 7 days: 347 up / 325 down (52% up)
- Typical move last 24h: ±0.167%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-30 11:15–11:30 | $48,687.73 | $48,864.01 | +0.362% | UP |
| 12-30 11:00–11:15 | $48,769.90 | $48,687.73 | -0.169% | DOWN |
| 12-30 10:45–11:00 | $48,691.56 | $48,769.90 | +0.161% | UP |
| 12-30 10:30–10:45 | $48,616.27 | $48,691.56 | +0.155% | UP |
| 12-30 10:15–10:30 | $48,643.01 | $48,616.27 | -0.055% | DOWN |
| 12-30 10:00–10:15 | $48,619.81 | $48,643.01 | +0.048% | UP |
| 12-30 09:45–10:00 | $48,633.11 | $48,619.81 | -0.027% | DOWN |
| 12-30 09:30–09:45 | $48,668.80 | $48,633.11 | -0.073% | DOWN |

## ETH

- Windows on record: 1482 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 52 up (YES) / 44 down (NO)
- Last 7 days: 353 up / 319 down (53% up)
- Typical move last 24h: ±0.180%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-30 11:15–11:30 | $1,577.14 | $1,584.67 | +0.477% | UP |
| 12-30 11:00–11:15 | $1,578.37 | $1,577.14 | -0.078% | DOWN |
| 12-30 10:45–11:00 | $1,575.06 | $1,578.37 | +0.210% | UP |
| 12-30 10:30–10:45 | $1,573.62 | $1,575.06 | +0.091% | UP |
| 12-30 10:15–10:30 | $1,573.98 | $1,573.62 | -0.023% | DOWN |
| 12-30 10:00–10:15 | $1,572.79 | $1,573.98 | +0.076% | UP |
| 12-30 09:45–10:00 | $1,573.87 | $1,572.79 | -0.069% | DOWN |
| 12-30 09:30–09:45 | $1,573.18 | $1,573.87 | +0.044% | UP |

Updated 2026-12-30 11:33 UTC. Data: `data/kalshi/windows15.csv`.
