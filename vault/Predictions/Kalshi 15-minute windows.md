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

- Windows on record: 1666 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 340 up / 332 down (51% up)
- Typical move last 24h: ±0.144%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-01 11:15–11:30 | $49,577.12 | $49,512.18 | -0.131% | DOWN |
| 01-01 11:00–11:15 | $49,512.75 | $49,577.12 | +0.130% | UP |
| 01-01 10:45–11:00 | $49,463.05 | $49,512.75 | +0.101% | UP |
| 01-01 10:30–10:45 | $49,397.43 | $49,463.05 | +0.133% | UP |
| 01-01 10:15–10:30 | $49,486.37 | $49,397.43 | -0.180% | DOWN |
| 01-01 10:00–10:15 | $49,432.61 | $49,486.37 | +0.109% | UP |
| 01-01 09:45–10:00 | $49,458.89 | $49,432.61 | -0.053% | DOWN |
| 01-01 09:30–09:45 | $49,456.47 | $49,458.89 | +0.005% | UP |

## ETH

- Windows on record: 1666 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 47 up (YES) / 49 down (NO)
- Last 7 days: 345 up / 327 down (51% up)
- Typical move last 24h: ±0.171%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-01 11:15–11:30 | $1,618.45 | $1,617.20 | -0.077% | DOWN |
| 01-01 11:00–11:15 | $1,617.32 | $1,618.45 | +0.070% | UP |
| 01-01 10:45–11:00 | $1,614.14 | $1,617.32 | +0.197% | UP |
| 01-01 10:30–10:45 | $1,611.73 | $1,614.14 | +0.149% | UP |
| 01-01 10:15–10:30 | $1,613.56 | $1,611.73 | -0.113% | DOWN |
| 01-01 10:00–10:15 | $1,609.78 | $1,613.56 | +0.235% | UP |
| 01-01 09:45–10:00 | $1,607.58 | $1,609.78 | +0.137% | UP |
| 01-01 09:30–09:45 | $1,606.42 | $1,607.58 | +0.072% | UP |

Updated 2027-01-01 11:33 UTC. Data: `data/kalshi/windows15.csv`.
