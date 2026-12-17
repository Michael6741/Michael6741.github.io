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

- Windows on record: 278 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 54 up (YES) / 42 down (NO)
- Last 7 days: 133 up / 145 down (48% up)
- Typical move last 24h: ±0.262%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-17 20:15–20:30 | $45,828.48 | $46,041.91 | +0.466% | UP |
| 12-17 20:00–20:15 | $45,847.36 | $45,828.48 | -0.041% | DOWN |
| 12-17 19:45–20:00 | $45,919.16 | $45,847.36 | -0.156% | DOWN |
| 12-17 19:30–19:45 | $45,881.19 | $45,919.16 | +0.083% | UP |
| 12-17 19:15–19:30 | $46,133.34 | $45,881.19 | -0.547% | DOWN |
| 12-17 19:00–19:15 | $46,166.55 | $46,133.34 | -0.072% | DOWN |
| 12-17 18:45–19:00 | $46,046.83 | $46,166.55 | +0.260% | UP |
| 12-17 18:30–18:45 | $46,166.25 | $46,046.83 | -0.259% | DOWN |

## ETH

- Windows on record: 278 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 59 up (YES) / 37 down (NO)
- Last 7 days: 147 up / 131 down (53% up)
- Typical move last 24h: ±0.269%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-17 20:15–20:30 | $1,490.35 | $1,489.63 | -0.048% | DOWN |
| 12-17 20:00–20:15 | $1,487.43 | $1,490.35 | +0.196% | UP |
| 12-17 19:45–20:00 | $1,488.01 | $1,487.43 | -0.039% | DOWN |
| 12-17 19:30–19:45 | $1,483.30 | $1,488.01 | +0.318% | UP |
| 12-17 19:15–19:30 | $1,487.93 | $1,483.30 | -0.311% | DOWN |
| 12-17 19:00–19:15 | $1,486.41 | $1,487.93 | +0.102% | UP |
| 12-17 18:45–19:00 | $1,485.54 | $1,486.41 | +0.059% | UP |
| 12-17 18:30–18:45 | $1,484.98 | $1,485.54 | +0.038% | UP |

Updated 2026-12-17 20:33 UTC. Data: `data/kalshi/windows15.csv`.
