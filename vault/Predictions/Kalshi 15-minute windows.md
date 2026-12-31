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

- Windows on record: 1550 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 347 up / 325 down (52% up)
- Typical move last 24h: ±0.248%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-31 04:15–04:30 | $51,168.44 | $51,058.34 | -0.215% | DOWN |
| 12-31 04:00–04:15 | $51,061.69 | $51,168.44 | +0.209% | UP |
| 12-31 03:45–04:00 | $50,985.87 | $51,061.69 | +0.149% | UP |
| 12-31 03:30–03:45 | $50,816.65 | $50,985.87 | +0.333% | UP |
| 12-31 03:15–03:30 | $50,740.03 | $50,816.65 | +0.151% | UP |
| 12-31 03:00–03:15 | $50,942.13 | $50,740.03 | -0.397% | DOWN |
| 12-31 02:45–03:00 | $50,857.82 | $50,942.13 | +0.166% | UP |
| 12-31 02:30–02:45 | $50,941.83 | $50,857.82 | -0.165% | DOWN |

## ETH

- Windows on record: 1550 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 54 up (YES) / 42 down (NO)
- Last 7 days: 351 up / 321 down (52% up)
- Typical move last 24h: ±0.267%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-31 04:15–04:30 | $1,645.00 | $1,641.25 | -0.228% | DOWN |
| 12-31 04:00–04:15 | $1,642.63 | $1,645.00 | +0.144% | UP |
| 12-31 03:45–04:00 | $1,641.74 | $1,642.63 | +0.054% | UP |
| 12-31 03:30–03:45 | $1,638.87 | $1,641.74 | +0.175% | UP |
| 12-31 03:15–03:30 | $1,638.97 | $1,638.87 | -0.006% | DOWN |
| 12-31 03:00–03:15 | $1,646.72 | $1,638.97 | -0.471% | DOWN |
| 12-31 02:45–03:00 | $1,643.59 | $1,646.72 | +0.190% | UP |
| 12-31 02:30–02:45 | $1,644.33 | $1,643.59 | -0.045% | DOWN |

Updated 2026-12-31 04:33 UTC. Data: `data/kalshi/windows15.csv`.
