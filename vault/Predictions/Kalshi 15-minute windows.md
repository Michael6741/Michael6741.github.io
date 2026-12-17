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

- Windows on record: 266 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 54 up (YES) / 42 down (NO)
- Last 7 days: 128 up / 138 down (48% up)
- Typical move last 24h: ±0.259%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-17 17:15–17:30 | $46,052.14 | $46,169.47 | +0.255% | UP |
| 12-17 17:00–17:15 | $45,698.03 | $46,052.14 | +0.775% | UP |
| 12-17 16:45–17:00 | $45,622.63 | $45,698.03 | +0.165% | UP |
| 12-17 16:30–16:45 | $45,552.48 | $45,622.63 | +0.154% | UP |
| 12-17 16:15–16:30 | $45,483.35 | $45,552.48 | +0.152% | UP |
| 12-17 16:00–16:15 | $45,481.69 | $45,483.35 | +0.004% | UP |
| 12-17 15:45–16:00 | $45,462.50 | $45,481.69 | +0.042% | UP |
| 12-17 15:30–15:45 | $45,277.19 | $45,462.50 | +0.409% | UP |

## ETH

- Windows on record: 266 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 60 up (YES) / 36 down (NO)
- Last 7 days: 141 up / 125 down (53% up)
- Typical move last 24h: ±0.276%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-17 17:15–17:30 | $1,496.05 | $1,496.31 | +0.017% | UP |
| 12-17 17:00–17:15 | $1,479.06 | $1,496.05 | +1.149% | UP |
| 12-17 16:45–17:00 | $1,469.37 | $1,479.06 | +0.659% | UP |
| 12-17 16:30–16:45 | $1,467.36 | $1,469.37 | +0.137% | UP |
| 12-17 16:15–16:30 | $1,467.54 | $1,467.36 | -0.012% | DOWN |
| 12-17 16:00–16:15 | $1,465.52 | $1,467.54 | +0.138% | UP |
| 12-17 15:45–16:00 | $1,463.29 | $1,465.52 | +0.152% | UP |
| 12-17 15:30–15:45 | $1,458.78 | $1,463.29 | +0.309% | UP |

Updated 2026-12-17 17:33 UTC. Data: `data/kalshi/windows15.csv`.
