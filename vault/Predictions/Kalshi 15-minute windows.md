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

- Windows on record: 935 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 334 up / 338 down (50% up)
- Typical move last 24h: ±0.198%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-24 18:30–18:45 | $48,878.83 | $48,618.31 | -0.533% | DOWN |
| 12-24 18:15–18:30 | $49,195.00 | $48,878.83 | -0.643% | DOWN |
| 12-24 18:00–18:15 | $49,526.11 | $49,195.00 | -0.669% | DOWN |
| 12-24 17:45–18:00 | $49,806.49 | $49,526.11 | -0.563% | DOWN |
| 12-24 17:30–17:45 | $49,686.01 | $49,806.49 | +0.242% | UP |
| 12-24 17:15–17:30 | $49,739.84 | $49,686.01 | -0.108% | DOWN |
| 12-24 17:00–17:15 | $49,762.15 | $49,739.84 | -0.045% | DOWN |
| 12-24 16:45–17:00 | $49,721.68 | $49,762.15 | +0.081% | UP |

## ETH

- Windows on record: 935 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 52 up (YES) / 44 down (NO)
- Last 7 days: 350 up / 322 down (52% up)
- Typical move last 24h: ±0.212%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-24 18:30–18:45 | $1,555.53 | $1,544.74 | -0.694% | DOWN |
| 12-24 18:15–18:30 | $1,566.77 | $1,555.53 | -0.717% | DOWN |
| 12-24 18:00–18:15 | $1,571.10 | $1,566.77 | -0.276% | DOWN |
| 12-24 17:45–18:00 | $1,581.72 | $1,571.10 | -0.671% | DOWN |
| 12-24 17:30–17:45 | $1,579.63 | $1,581.72 | +0.132% | UP |
| 12-24 17:15–17:30 | $1,579.99 | $1,579.63 | -0.023% | DOWN |
| 12-24 17:00–17:15 | $1,580.92 | $1,579.99 | -0.059% | DOWN |
| 12-24 16:45–17:00 | $1,579.88 | $1,580.92 | +0.066% | UP |

Updated 2026-12-24 18:50 UTC. Data: `data/kalshi/windows15.csv`.
