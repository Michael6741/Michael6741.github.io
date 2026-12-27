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

- Windows on record: 1183 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 347 up / 325 down (52% up)
- Typical move last 24h: ±0.111%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-27 08:30–08:45 | $49,743.46 | $49,765.26 | +0.044% | UP |
| 12-27 08:15–08:30 | $49,605.80 | $49,743.46 | +0.278% | UP |
| 12-27 08:00–08:15 | $49,571.32 | $49,605.80 | +0.070% | UP |
| 12-27 07:45–08:00 | $49,605.60 | $49,571.32 | -0.069% | DOWN |
| 12-27 07:30–07:45 | $49,488.90 | $49,605.60 | +0.236% | UP |
| 12-27 07:15–07:30 | $49,499.39 | $49,488.90 | -0.021% | DOWN |
| 12-27 07:00–07:15 | $49,297.47 | $49,499.39 | +0.410% | UP |
| 12-27 06:45–07:00 | $49,297.12 | $49,297.47 | +0.001% | UP |

## ETH

- Windows on record: 1183 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 54 up (YES) / 42 down (NO)
- Last 7 days: 360 up / 312 down (54% up)
- Typical move last 24h: ±0.121%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-27 08:30–08:45 | $1,596.45 | $1,597.19 | +0.046% | UP |
| 12-27 08:15–08:30 | $1,591.20 | $1,596.45 | +0.330% | UP |
| 12-27 08:00–08:15 | $1,589.62 | $1,591.20 | +0.099% | UP |
| 12-27 07:45–08:00 | $1,591.17 | $1,589.62 | -0.097% | DOWN |
| 12-27 07:30–07:45 | $1,584.96 | $1,591.17 | +0.392% | UP |
| 12-27 07:15–07:30 | $1,586.01 | $1,584.96 | -0.066% | DOWN |
| 12-27 07:00–07:15 | $1,581.13 | $1,586.01 | +0.309% | UP |
| 12-27 06:45–07:00 | $1,580.22 | $1,581.13 | +0.058% | UP |

Updated 2026-12-27 08:55 UTC. Data: `data/kalshi/windows15.csv`.
