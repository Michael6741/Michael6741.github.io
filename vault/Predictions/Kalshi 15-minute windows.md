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

- Windows on record: 1563 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 346 up / 326 down (51% up)
- Typical move last 24h: ±0.248%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-31 07:30–07:45 | $51,031.24 | $51,218.79 | +0.367% | UP |
| 12-31 07:15–07:30 | $50,812.16 | $51,031.24 | +0.431% | UP |
| 12-31 07:00–07:15 | $50,923.98 | $50,812.16 | -0.220% | DOWN |
| 12-31 06:45–07:00 | $51,116.38 | $50,923.98 | -0.376% | DOWN |
| 12-31 06:30–06:45 | $51,124.27 | $51,116.38 | -0.015% | DOWN |
| 12-31 06:15–06:30 | $51,270.95 | $51,124.27 | -0.286% | DOWN |
| 12-31 06:00–06:15 | $51,353.75 | $51,270.95 | -0.161% | DOWN |
| 12-31 05:45–06:00 | $51,204.68 | $51,353.75 | +0.291% | UP |

## ETH

- Windows on record: 1563 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 52 up (YES) / 44 down (NO)
- Last 7 days: 351 up / 321 down (52% up)
- Typical move last 24h: ±0.251%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-31 07:30–07:45 | $1,643.24 | $1,646.51 | +0.199% | UP |
| 12-31 07:15–07:30 | $1,637.14 | $1,643.24 | +0.373% | UP |
| 12-31 07:00–07:15 | $1,641.16 | $1,637.14 | -0.245% | DOWN |
| 12-31 06:45–07:00 | $1,645.99 | $1,641.16 | -0.293% | DOWN |
| 12-31 06:30–06:45 | $1,646.96 | $1,645.99 | -0.059% | DOWN |
| 12-31 06:15–06:30 | $1,650.69 | $1,646.96 | -0.226% | DOWN |
| 12-31 06:00–06:15 | $1,651.87 | $1,650.69 | -0.071% | DOWN |
| 12-31 05:45–06:00 | $1,647.01 | $1,651.87 | +0.295% | UP |

Updated 2026-12-31 08:33 UTC. Data: `data/kalshi/windows15.csv`.
