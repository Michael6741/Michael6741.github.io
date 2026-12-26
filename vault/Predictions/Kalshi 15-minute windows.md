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

- Windows on record: 1070 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 54 up (YES) / 42 down (NO)
- Last 7 days: 345 up / 327 down (51% up)
- Typical move last 24h: ±0.209%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-26 04:15–04:30 | $48,907.42 | $48,829.46 | -0.159% | DOWN |
| 12-26 04:00–04:15 | $48,992.34 | $48,907.42 | -0.173% | DOWN |
| 12-26 03:45–04:00 | $49,443.77 | $48,992.34 | -0.913% | DOWN |
| 12-26 03:30–03:45 | $49,393.41 | $49,443.77 | +0.102% | UP |
| 12-26 03:15–03:30 | $49,349.61 | $49,393.41 | +0.089% | UP |
| 12-26 03:00–03:15 | $49,506.96 | $49,349.61 | -0.318% | DOWN |
| 12-26 02:45–03:00 | $49,813.39 | $49,506.96 | -0.615% | DOWN |
| 12-26 02:30–02:45 | $50,011.06 | $49,813.39 | -0.395% | DOWN |

## ETH

- Windows on record: 1070 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 357 up / 315 down (53% up)
- Typical move last 24h: ±0.237%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-26 04:15–04:30 | $1,559.04 | $1,554.50 | -0.291% | DOWN |
| 12-26 04:00–04:15 | $1,561.60 | $1,559.04 | -0.164% | DOWN |
| 12-26 03:45–04:00 | $1,573.62 | $1,561.60 | -0.764% | DOWN |
| 12-26 03:30–03:45 | $1,570.40 | $1,573.62 | +0.205% | UP |
| 12-26 03:15–03:30 | $1,568.23 | $1,570.40 | +0.138% | UP |
| 12-26 03:00–03:15 | $1,570.91 | $1,568.23 | -0.171% | DOWN |
| 12-26 02:45–03:00 | $1,584.05 | $1,570.91 | -0.830% | DOWN |
| 12-26 02:30–02:45 | $1,587.91 | $1,584.05 | -0.243% | DOWN |

Updated 2026-12-26 04:34 UTC. Data: `data/kalshi/windows15.csv`.
