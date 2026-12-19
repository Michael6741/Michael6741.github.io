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

- Windows on record: 413 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 45 up (YES) / 51 down (NO)
- Last 7 days: 194 up / 219 down (47% up)
- Typical move last 24h: ±0.254%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-19 06:00–06:15 | $47,031.26 | $46,951.24 | -0.170% | DOWN |
| 12-19 05:45–06:00 | $46,922.69 | $47,031.26 | +0.231% | UP |
| 12-19 05:30–05:45 | $46,929.99 | $46,922.69 | -0.016% | DOWN |
| 12-19 05:15–05:30 | $46,838.54 | $46,929.99 | +0.195% | UP |
| 12-19 05:00–05:15 | $46,881.97 | $46,838.54 | -0.093% | DOWN |
| 12-19 04:45–05:00 | $46,901.06 | $46,881.97 | -0.041% | DOWN |
| 12-19 04:30–04:45 | $46,937.32 | $46,901.06 | -0.077% | DOWN |
| 12-19 04:15–04:30 | $46,963.35 | $46,937.32 | -0.055% | DOWN |

## ETH

- Windows on record: 413 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 211 up / 202 down (51% up)
- Typical move last 24h: ±0.286%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-19 06:00–06:15 | $1,566.86 | $1,561.78 | -0.324% | DOWN |
| 12-19 05:45–06:00 | $1,557.65 | $1,566.86 | +0.591% | UP |
| 12-19 05:30–05:45 | $1,554.14 | $1,557.65 | +0.226% | UP |
| 12-19 05:15–05:30 | $1,551.18 | $1,554.14 | +0.191% | UP |
| 12-19 05:00–05:15 | $1,555.95 | $1,551.18 | -0.307% | DOWN |
| 12-19 04:45–05:00 | $1,555.45 | $1,555.95 | +0.032% | UP |
| 12-19 04:30–04:45 | $1,555.63 | $1,555.45 | -0.012% | DOWN |
| 12-19 04:15–04:30 | $1,557.77 | $1,555.63 | -0.137% | DOWN |

Updated 2026-12-19 06:19 UTC. Data: `data/kalshi/windows15.csv`.
