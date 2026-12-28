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

- Windows on record: 1274 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 47 up (YES) / 49 down (NO)
- Last 7 days: 348 up / 324 down (52% up)
- Typical move last 24h: ±0.188%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-28 07:15–07:30 | $47,951.66 | $47,868.00 | -0.174% | DOWN |
| 12-28 07:00–07:15 | $48,340.43 | $47,951.66 | -0.804% | DOWN |
| 12-28 06:45–07:00 | $48,208.37 | $48,340.43 | +0.274% | UP |
| 12-28 06:30–06:45 | $48,370.02 | $48,208.37 | -0.334% | DOWN |
| 12-28 06:15–06:30 | $48,346.04 | $48,370.02 | +0.050% | UP |
| 12-28 06:00–06:15 | $48,338.06 | $48,346.04 | +0.017% | UP |
| 12-28 05:45–06:00 | $48,348.82 | $48,338.06 | -0.022% | DOWN |
| 12-28 05:30–05:45 | $48,293.76 | $48,348.82 | +0.114% | UP |

## ETH

- Windows on record: 1274 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 358 up / 314 down (53% up)
- Typical move last 24h: ±0.192%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-28 07:15–07:30 | $1,535.19 | $1,530.57 | -0.301% | DOWN |
| 12-28 07:00–07:15 | $1,547.51 | $1,535.19 | -0.796% | DOWN |
| 12-28 06:45–07:00 | $1,544.97 | $1,547.51 | +0.164% | UP |
| 12-28 06:30–06:45 | $1,554.47 | $1,544.97 | -0.611% | DOWN |
| 12-28 06:15–06:30 | $1,553.39 | $1,554.47 | +0.070% | UP |
| 12-28 06:00–06:15 | $1,554.51 | $1,553.39 | -0.072% | DOWN |
| 12-28 05:45–06:00 | $1,555.52 | $1,554.51 | -0.065% | DOWN |
| 12-28 05:30–05:45 | $1,554.55 | $1,555.52 | +0.062% | UP |

Updated 2026-12-28 07:34 UTC. Data: `data/kalshi/windows15.csv`.
