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

- Windows on record: 1658 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 341 up / 331 down (51% up)
- Typical move last 24h: ±0.156%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-01 09:15–09:30 | $49,437.08 | $49,456.47 | +0.039% | UP |
| 01-01 09:00–09:15 | $49,332.64 | $49,437.08 | +0.212% | UP |
| 01-01 08:45–09:00 | $49,363.53 | $49,332.64 | -0.063% | DOWN |
| 01-01 08:30–08:45 | $49,355.90 | $49,363.53 | +0.015% | UP |
| 01-01 08:15–08:30 | $49,346.77 | $49,355.90 | +0.018% | UP |
| 01-01 08:00–08:15 | $49,352.51 | $49,346.77 | -0.012% | DOWN |
| 01-01 07:45–08:00 | $49,287.65 | $49,352.51 | +0.132% | UP |
| 01-01 07:30–07:45 | $49,265.64 | $49,287.65 | +0.045% | UP |

## ETH

- Windows on record: 1658 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 46 up (YES) / 50 down (NO)
- Last 7 days: 344 up / 328 down (51% up)
- Typical move last 24h: ±0.174%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-01 09:15–09:30 | $1,604.38 | $1,606.42 | +0.127% | UP |
| 01-01 09:00–09:15 | $1,599.30 | $1,604.38 | +0.318% | UP |
| 01-01 08:45–09:00 | $1,600.77 | $1,599.30 | -0.092% | DOWN |
| 01-01 08:30–08:45 | $1,600.96 | $1,600.77 | -0.012% | DOWN |
| 01-01 08:15–08:30 | $1,598.58 | $1,600.96 | +0.149% | UP |
| 01-01 08:00–08:15 | $1,598.36 | $1,598.58 | +0.014% | UP |
| 01-01 07:45–08:00 | $1,596.28 | $1,598.36 | +0.130% | UP |
| 01-01 07:30–07:45 | $1,596.57 | $1,596.28 | -0.018% | DOWN |

Updated 2027-01-01 09:34 UTC. Data: `data/kalshi/windows15.csv`.
