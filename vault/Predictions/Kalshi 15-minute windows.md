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

- Windows on record: 1486 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 346 up / 326 down (51% up)
- Typical move last 24h: ±0.167%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-30 12:15–12:30 | $48,674.98 | $48,658.24 | -0.034% | DOWN |
| 12-30 12:00–12:15 | $48,622.60 | $48,674.98 | +0.108% | UP |
| 12-30 11:45–12:00 | $48,816.62 | $48,622.60 | -0.397% | DOWN |
| 12-30 11:30–11:45 | $48,864.01 | $48,816.62 | -0.097% | DOWN |
| 12-30 11:15–11:30 | $48,687.73 | $48,864.01 | +0.362% | UP |
| 12-30 11:00–11:15 | $48,769.90 | $48,687.73 | -0.169% | DOWN |
| 12-30 10:45–11:00 | $48,691.56 | $48,769.90 | +0.161% | UP |
| 12-30 10:30–10:45 | $48,616.27 | $48,691.56 | +0.155% | UP |

## ETH

- Windows on record: 1486 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 351 up / 321 down (52% up)
- Typical move last 24h: ±0.185%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-30 12:15–12:30 | $1,574.97 | $1,577.10 | +0.135% | UP |
| 12-30 12:00–12:15 | $1,578.00 | $1,574.97 | -0.192% | DOWN |
| 12-30 11:45–12:00 | $1,583.69 | $1,578.00 | -0.359% | DOWN |
| 12-30 11:30–11:45 | $1,584.67 | $1,583.69 | -0.062% | DOWN |
| 12-30 11:15–11:30 | $1,577.14 | $1,584.67 | +0.477% | UP |
| 12-30 11:00–11:15 | $1,578.37 | $1,577.14 | -0.078% | DOWN |
| 12-30 10:45–11:00 | $1,575.06 | $1,578.37 | +0.210% | UP |
| 12-30 10:30–10:45 | $1,573.62 | $1,575.06 | +0.091% | UP |

Updated 2026-12-30 12:34 UTC. Data: `data/kalshi/windows15.csv`.
