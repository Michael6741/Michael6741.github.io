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

- Windows on record: 1254 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 347 up / 325 down (52% up)
- Typical move last 24h: ±0.169%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-28 02:15–02:30 | $48,685.45 | $48,716.71 | +0.064% | UP |
| 12-28 02:00–02:15 | $48,777.95 | $48,685.45 | -0.190% | DOWN |
| 12-28 01:45–02:00 | $48,932.04 | $48,777.95 | -0.315% | DOWN |
| 12-28 01:30–01:45 | $48,979.39 | $48,932.04 | -0.097% | DOWN |
| 12-28 01:15–01:30 | $49,195.90 | $48,979.39 | -0.440% | DOWN |
| 12-28 01:00–01:15 | $49,186.22 | $49,195.90 | +0.020% | UP |
| 12-28 00:45–01:00 | $49,081.50 | $49,186.22 | +0.213% | UP |
| 12-28 00:30–00:45 | $49,167.24 | $49,081.50 | -0.174% | DOWN |

## ETH

- Windows on record: 1254 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 53 up (YES) / 43 down (NO)
- Last 7 days: 357 up / 315 down (53% up)
- Typical move last 24h: ±0.171%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-28 02:15–02:30 | $1,563.62 | $1,563.41 | -0.013% | DOWN |
| 12-28 02:00–02:15 | $1,563.73 | $1,563.62 | -0.007% | DOWN |
| 12-28 01:45–02:00 | $1,567.03 | $1,563.73 | -0.211% | DOWN |
| 12-28 01:30–01:45 | $1,569.33 | $1,567.03 | -0.147% | DOWN |
| 12-28 01:15–01:30 | $1,575.50 | $1,569.33 | -0.392% | DOWN |
| 12-28 01:00–01:15 | $1,575.20 | $1,575.50 | +0.019% | UP |
| 12-28 00:45–01:00 | $1,573.03 | $1,575.20 | +0.138% | UP |
| 12-28 00:30–00:45 | $1,576.54 | $1,573.03 | -0.223% | DOWN |

Updated 2026-12-28 02:35 UTC. Data: `data/kalshi/windows15.csv`.
