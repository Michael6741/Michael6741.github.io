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

- Windows on record: 274 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 54 up (YES) / 42 down (NO)
- Last 7 days: 131 up / 143 down (48% up)
- Typical move last 24h: ±0.264%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-17 19:15–19:30 | $46,133.34 | $45,881.19 | -0.547% | DOWN |
| 12-17 19:00–19:15 | $46,166.55 | $46,133.34 | -0.072% | DOWN |
| 12-17 18:45–19:00 | $46,046.83 | $46,166.55 | +0.260% | UP |
| 12-17 18:30–18:45 | $46,166.25 | $46,046.83 | -0.259% | DOWN |
| 12-17 18:15–18:30 | $46,392.16 | $46,166.25 | -0.487% | DOWN |
| 12-17 18:00–18:15 | $46,232.35 | $46,392.16 | +0.346% | UP |
| 12-17 17:45–18:00 | $46,141.42 | $46,232.35 | +0.197% | UP |
| 12-17 17:30–17:45 | $46,169.47 | $46,141.42 | -0.061% | DOWN |

## ETH

- Windows on record: 274 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 60 up (YES) / 36 down (NO)
- Last 7 days: 145 up / 129 down (53% up)
- Typical move last 24h: ±0.271%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-17 19:15–19:30 | $1,487.93 | $1,483.30 | -0.311% | DOWN |
| 12-17 19:00–19:15 | $1,486.41 | $1,487.93 | +0.102% | UP |
| 12-17 18:45–19:00 | $1,485.54 | $1,486.41 | +0.059% | UP |
| 12-17 18:30–18:45 | $1,484.98 | $1,485.54 | +0.038% | UP |
| 12-17 18:15–18:30 | $1,489.38 | $1,484.98 | -0.295% | DOWN |
| 12-17 18:00–18:15 | $1,491.24 | $1,489.38 | -0.125% | DOWN |
| 12-17 17:45–18:00 | $1,491.00 | $1,491.24 | +0.016% | UP |
| 12-17 17:30–17:45 | $1,496.31 | $1,491.00 | -0.355% | DOWN |

Updated 2026-12-17 19:34 UTC. Data: `data/kalshi/windows15.csv`.
