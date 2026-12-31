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

- Windows on record: 1538 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 345 up / 327 down (51% up)
- Typical move last 24h: ±0.242%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-31 01:15–01:30 | $51,377.29 | $51,406.14 | +0.056% | UP |
| 12-31 01:00–01:15 | $50,988.69 | $51,377.29 | +0.762% | UP |
| 12-31 00:45–01:00 | $50,870.80 | $50,988.69 | +0.232% | UP |
| 12-31 00:30–00:45 | $50,685.37 | $50,870.80 | +0.366% | UP |
| 12-31 00:15–00:30 | $49,928.60 | $50,685.37 | +1.516% | UP |
| 12-31 00:00–00:15 | $49,939.42 | $49,928.60 | -0.022% | DOWN |
| 12-30 23:45–00:00 | $49,728.94 | $49,939.42 | +0.423% | UP |
| 12-30 23:30–23:45 | $49,748.81 | $49,728.94 | -0.040% | DOWN |

## ETH

- Windows on record: 1538 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 53 up (YES) / 43 down (NO)
- Last 7 days: 351 up / 321 down (52% up)
- Typical move last 24h: ±0.262%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-31 01:15–01:30 | $1,645.76 | $1,651.65 | +0.358% | UP |
| 12-31 01:00–01:15 | $1,634.49 | $1,645.76 | +0.690% | UP |
| 12-31 00:45–01:00 | $1,622.85 | $1,634.49 | +0.717% | UP |
| 12-31 00:30–00:45 | $1,614.11 | $1,622.85 | +0.541% | UP |
| 12-31 00:15–00:30 | $1,595.72 | $1,614.11 | +1.153% | UP |
| 12-31 00:00–00:15 | $1,594.73 | $1,595.72 | +0.062% | UP |
| 12-30 23:45–00:00 | $1,585.93 | $1,594.73 | +0.555% | UP |
| 12-30 23:30–23:45 | $1,581.23 | $1,585.93 | +0.297% | UP |

Updated 2026-12-31 01:34 UTC. Data: `data/kalshi/windows15.csv`.
