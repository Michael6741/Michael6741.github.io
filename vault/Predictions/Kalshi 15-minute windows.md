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

- Windows on record: 1662 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 340 up / 332 down (51% up)
- Typical move last 24h: ±0.150%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-01 10:15–10:30 | $49,486.37 | $49,397.43 | -0.180% | DOWN |
| 01-01 10:00–10:15 | $49,432.61 | $49,486.37 | +0.109% | UP |
| 01-01 09:45–10:00 | $49,458.89 | $49,432.61 | -0.053% | DOWN |
| 01-01 09:30–09:45 | $49,456.47 | $49,458.89 | +0.005% | UP |
| 01-01 09:15–09:30 | $49,437.08 | $49,456.47 | +0.039% | UP |
| 01-01 09:00–09:15 | $49,332.64 | $49,437.08 | +0.212% | UP |
| 01-01 08:45–09:00 | $49,363.53 | $49,332.64 | -0.063% | DOWN |
| 01-01 08:30–08:45 | $49,355.90 | $49,363.53 | +0.015% | UP |

## ETH

- Windows on record: 1662 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 47 up (YES) / 49 down (NO)
- Last 7 days: 345 up / 327 down (51% up)
- Typical move last 24h: ±0.172%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-01 10:15–10:30 | $1,613.56 | $1,611.73 | -0.113% | DOWN |
| 01-01 10:00–10:15 | $1,609.78 | $1,613.56 | +0.235% | UP |
| 01-01 09:45–10:00 | $1,607.58 | $1,609.78 | +0.137% | UP |
| 01-01 09:30–09:45 | $1,606.42 | $1,607.58 | +0.072% | UP |
| 01-01 09:15–09:30 | $1,604.38 | $1,606.42 | +0.127% | UP |
| 01-01 09:00–09:15 | $1,599.30 | $1,604.38 | +0.318% | UP |
| 01-01 08:45–09:00 | $1,600.77 | $1,599.30 | -0.092% | DOWN |
| 01-01 08:30–08:45 | $1,600.96 | $1,600.77 | -0.012% | DOWN |

Updated 2027-01-01 10:33 UTC. Data: `data/kalshi/windows15.csv`.
