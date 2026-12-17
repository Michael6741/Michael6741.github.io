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

- Windows on record: 270 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 56 up (YES) / 40 down (NO)
- Last 7 days: 130 up / 140 down (48% up)
- Typical move last 24h: ±0.260%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-17 18:15–18:30 | $46,392.16 | $46,166.25 | -0.487% | DOWN |
| 12-17 18:00–18:15 | $46,232.35 | $46,392.16 | +0.346% | UP |
| 12-17 17:45–18:00 | $46,141.42 | $46,232.35 | +0.197% | UP |
| 12-17 17:30–17:45 | $46,169.47 | $46,141.42 | -0.061% | DOWN |
| 12-17 17:15–17:30 | $46,052.14 | $46,169.47 | +0.255% | UP |
| 12-17 17:00–17:15 | $45,698.03 | $46,052.14 | +0.775% | UP |
| 12-17 16:45–17:00 | $45,622.63 | $45,698.03 | +0.165% | UP |
| 12-17 16:30–16:45 | $45,552.48 | $45,622.63 | +0.154% | UP |

## ETH

- Windows on record: 270 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 60 up (YES) / 36 down (NO)
- Last 7 days: 142 up / 128 down (53% up)
- Typical move last 24h: ±0.271%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-17 18:15–18:30 | $1,489.38 | $1,484.98 | -0.295% | DOWN |
| 12-17 18:00–18:15 | $1,491.24 | $1,489.38 | -0.125% | DOWN |
| 12-17 17:45–18:00 | $1,491.00 | $1,491.24 | +0.016% | UP |
| 12-17 17:30–17:45 | $1,496.31 | $1,491.00 | -0.355% | DOWN |
| 12-17 17:15–17:30 | $1,496.05 | $1,496.31 | +0.017% | UP |
| 12-17 17:00–17:15 | $1,479.06 | $1,496.05 | +1.149% | UP |
| 12-17 16:45–17:00 | $1,469.37 | $1,479.06 | +0.659% | UP |
| 12-17 16:30–16:45 | $1,467.36 | $1,469.37 | +0.137% | UP |

Updated 2026-12-17 18:33 UTC. Data: `data/kalshi/windows15.csv`.
