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

- Windows on record: 1098 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 350 up / 322 down (52% up)
- Typical move last 24h: ±0.183%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-26 11:15–11:30 | $49,333.09 | $49,225.48 | -0.218% | DOWN |
| 12-26 11:00–11:15 | $49,357.58 | $49,333.09 | -0.050% | DOWN |
| 12-26 10:45–11:00 | $48,992.34 | $49,357.58 | +0.746% | UP |
| 12-26 10:30–10:45 | $48,896.89 | $48,992.34 | +0.195% | UP |
| 12-26 10:15–10:30 | $48,856.91 | $48,896.89 | +0.082% | UP |
| 12-26 10:00–10:15 | $48,796.10 | $48,856.91 | +0.125% | UP |
| 12-26 09:45–10:00 | $48,944.44 | $48,796.10 | -0.303% | DOWN |
| 12-26 09:30–09:45 | $49,065.41 | $48,944.44 | -0.246% | DOWN |

## ETH

- Windows on record: 1098 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 358 up / 314 down (53% up)
- Typical move last 24h: ±0.207%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-26 11:15–11:30 | $1,574.46 | $1,571.19 | -0.208% | DOWN |
| 12-26 11:00–11:15 | $1,574.01 | $1,574.46 | +0.029% | UP |
| 12-26 10:45–11:00 | $1,565.41 | $1,574.01 | +0.549% | UP |
| 12-26 10:30–10:45 | $1,562.88 | $1,565.41 | +0.162% | UP |
| 12-26 10:15–10:30 | $1,561.72 | $1,562.88 | +0.074% | UP |
| 12-26 10:00–10:15 | $1,558.40 | $1,561.72 | +0.213% | UP |
| 12-26 09:45–10:00 | $1,563.56 | $1,558.40 | -0.330% | DOWN |
| 12-26 09:30–09:45 | $1,567.07 | $1,563.56 | -0.224% | DOWN |

Updated 2026-12-26 11:33 UTC. Data: `data/kalshi/windows15.csv`.
