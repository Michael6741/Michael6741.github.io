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

- Windows on record: 1558 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 348 up / 324 down (52% up)
- Typical move last 24h: ±0.244%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-31 06:15–06:30 | $51,270.95 | $51,124.27 | -0.286% | DOWN |
| 12-31 06:00–06:15 | $51,353.75 | $51,270.95 | -0.161% | DOWN |
| 12-31 05:45–06:00 | $51,204.68 | $51,353.75 | +0.291% | UP |
| 12-31 05:30–05:45 | $51,154.28 | $51,204.68 | +0.099% | UP |
| 12-31 05:15–05:30 | $51,256.93 | $51,154.28 | -0.200% | DOWN |
| 12-31 05:00–05:15 | $51,304.19 | $51,256.93 | -0.092% | DOWN |
| 12-31 04:45–05:00 | $51,161.11 | $51,304.19 | +0.280% | UP |
| 12-31 04:30–04:45 | $51,058.34 | $51,161.11 | +0.201% | UP |

## ETH

- Windows on record: 1558 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 352 up / 320 down (52% up)
- Typical move last 24h: ±0.252%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-31 06:15–06:30 | $1,650.69 | $1,646.96 | -0.226% | DOWN |
| 12-31 06:00–06:15 | $1,651.87 | $1,650.69 | -0.071% | DOWN |
| 12-31 05:45–06:00 | $1,647.01 | $1,651.87 | +0.295% | UP |
| 12-31 05:30–05:45 | $1,643.11 | $1,647.01 | +0.237% | UP |
| 12-31 05:15–05:30 | $1,645.42 | $1,643.11 | -0.140% | DOWN |
| 12-31 05:00–05:15 | $1,646.53 | $1,645.42 | -0.067% | DOWN |
| 12-31 04:45–05:00 | $1,643.40 | $1,646.53 | +0.191% | UP |
| 12-31 04:30–04:45 | $1,641.25 | $1,643.40 | +0.131% | UP |

Updated 2026-12-31 06:33 UTC. Data: `data/kalshi/windows15.csv`.
