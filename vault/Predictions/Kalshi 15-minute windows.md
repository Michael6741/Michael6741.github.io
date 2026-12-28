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

- Windows on record: 1278 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 45 up (YES) / 51 down (NO)
- Last 7 days: 347 up / 325 down (52% up)
- Typical move last 24h: ±0.188%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-28 08:15–08:30 | $47,952.42 | $47,941.05 | -0.024% | DOWN |
| 12-28 08:00–08:15 | $47,965.05 | $47,952.42 | -0.026% | DOWN |
| 12-28 07:45–08:00 | $47,773.61 | $47,965.05 | +0.401% | UP |
| 12-28 07:30–07:45 | $47,868.00 | $47,773.61 | -0.197% | DOWN |
| 12-28 07:15–07:30 | $47,951.66 | $47,868.00 | -0.174% | DOWN |
| 12-28 07:00–07:15 | $48,340.43 | $47,951.66 | -0.804% | DOWN |
| 12-28 06:45–07:00 | $48,208.37 | $48,340.43 | +0.274% | UP |
| 12-28 06:30–06:45 | $48,370.02 | $48,208.37 | -0.334% | DOWN |

## ETH

- Windows on record: 1278 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 357 up / 315 down (53% up)
- Typical move last 24h: ±0.190%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-28 08:15–08:30 | $1,528.82 | $1,529.34 | +0.034% | UP |
| 12-28 08:00–08:15 | $1,529.88 | $1,528.82 | -0.069% | DOWN |
| 12-28 07:45–08:00 | $1,525.49 | $1,529.88 | +0.288% | UP |
| 12-28 07:30–07:45 | $1,530.57 | $1,525.49 | -0.332% | DOWN |
| 12-28 07:15–07:30 | $1,535.19 | $1,530.57 | -0.301% | DOWN |
| 12-28 07:00–07:15 | $1,547.51 | $1,535.19 | -0.796% | DOWN |
| 12-28 06:45–07:00 | $1,544.97 | $1,547.51 | +0.164% | UP |
| 12-28 06:30–06:45 | $1,554.47 | $1,544.97 | -0.611% | DOWN |

Updated 2026-12-28 08:33 UTC. Data: `data/kalshi/windows15.csv`.
