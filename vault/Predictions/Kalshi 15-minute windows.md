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

- Windows on record: 1653 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 46 up (YES) / 50 down (NO)
- Last 7 days: 340 up / 332 down (51% up)
- Typical move last 24h: ±0.166%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-01 08:00–08:15 | $49,352.51 | $49,346.77 | -0.012% | DOWN |
| 01-01 07:45–08:00 | $49,287.65 | $49,352.51 | +0.132% | UP |
| 01-01 07:30–07:45 | $49,265.64 | $49,287.65 | +0.045% | UP |
| 01-01 07:15–07:30 | $49,300.42 | $49,265.64 | -0.070% | DOWN |
| 01-01 07:00–07:15 | $49,335.97 | $49,300.42 | -0.072% | DOWN |
| 01-01 06:45–07:00 | $49,322.03 | $49,335.97 | +0.028% | UP |
| 01-01 06:30–06:45 | $49,267.29 | $49,322.03 | +0.111% | UP |
| 01-01 06:15–06:30 | $49,130.77 | $49,267.29 | +0.278% | UP |

## ETH

- Windows on record: 1653 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 44 up (YES) / 52 down (NO)
- Last 7 days: 344 up / 328 down (51% up)
- Typical move last 24h: ±0.179%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-01 08:00–08:15 | $1,598.36 | $1,598.58 | +0.014% | UP |
| 01-01 07:45–08:00 | $1,596.28 | $1,598.36 | +0.130% | UP |
| 01-01 07:30–07:45 | $1,596.57 | $1,596.28 | -0.018% | DOWN |
| 01-01 07:15–07:30 | $1,598.54 | $1,596.57 | -0.123% | DOWN |
| 01-01 07:00–07:15 | $1,600.74 | $1,598.54 | -0.137% | DOWN |
| 01-01 06:45–07:00 | $1,600.45 | $1,600.74 | +0.018% | UP |
| 01-01 06:30–06:45 | $1,598.88 | $1,600.45 | +0.098% | UP |
| 01-01 06:15–06:30 | $1,593.57 | $1,598.88 | +0.333% | UP |

Updated 2027-01-01 08:27 UTC. Data: `data/kalshi/windows15.csv`.
