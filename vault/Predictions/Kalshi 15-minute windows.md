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

- Windows on record: 1554 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 349 up / 323 down (52% up)
- Typical move last 24h: ±0.238%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-31 05:15–05:30 | $51,256.93 | $51,154.28 | -0.200% | DOWN |
| 12-31 05:00–05:15 | $51,304.19 | $51,256.93 | -0.092% | DOWN |
| 12-31 04:45–05:00 | $51,161.11 | $51,304.19 | +0.280% | UP |
| 12-31 04:30–04:45 | $51,058.34 | $51,161.11 | +0.201% | UP |
| 12-31 04:15–04:30 | $51,168.44 | $51,058.34 | -0.215% | DOWN |
| 12-31 04:00–04:15 | $51,061.69 | $51,168.44 | +0.209% | UP |
| 12-31 03:45–04:00 | $50,985.87 | $51,061.69 | +0.149% | UP |
| 12-31 03:30–03:45 | $50,816.65 | $50,985.87 | +0.333% | UP |

## ETH

- Windows on record: 1554 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 52 up (YES) / 44 down (NO)
- Last 7 days: 352 up / 320 down (52% up)
- Typical move last 24h: ±0.250%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-31 05:15–05:30 | $1,645.42 | $1,643.11 | -0.140% | DOWN |
| 12-31 05:00–05:15 | $1,646.53 | $1,645.42 | -0.067% | DOWN |
| 12-31 04:45–05:00 | $1,643.40 | $1,646.53 | +0.191% | UP |
| 12-31 04:30–04:45 | $1,641.25 | $1,643.40 | +0.131% | UP |
| 12-31 04:15–04:30 | $1,645.00 | $1,641.25 | -0.228% | DOWN |
| 12-31 04:00–04:15 | $1,642.63 | $1,645.00 | +0.144% | UP |
| 12-31 03:45–04:00 | $1,641.74 | $1,642.63 | +0.054% | UP |
| 12-31 03:30–03:45 | $1,638.87 | $1,641.74 | +0.175% | UP |

Updated 2026-12-31 05:34 UTC. Data: `data/kalshi/windows15.csv`.
