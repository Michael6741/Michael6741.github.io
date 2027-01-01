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

- Windows on record: 1678 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 335 up / 337 down (50% up)
- Typical move last 24h: ±0.143%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-01 14:15–14:30 | $49,349.91 | $49,144.18 | -0.417% | DOWN |
| 01-01 14:00–14:15 | $49,469.63 | $49,349.91 | -0.242% | DOWN |
| 01-01 13:45–14:00 | $49,497.33 | $49,469.63 | -0.056% | DOWN |
| 01-01 13:30–13:45 | $49,442.68 | $49,497.33 | +0.111% | UP |
| 01-01 13:15–13:30 | $49,465.78 | $49,442.68 | -0.047% | DOWN |
| 01-01 13:00–13:15 | $49,321.35 | $49,465.78 | +0.293% | UP |
| 01-01 12:45–13:00 | $49,383.88 | $49,321.35 | -0.127% | DOWN |
| 01-01 12:30–12:45 | $49,361.67 | $49,383.88 | +0.045% | UP |

## ETH

- Windows on record: 1678 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 47 up (YES) / 49 down (NO)
- Last 7 days: 342 up / 330 down (51% up)
- Typical move last 24h: ±0.172%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-01 14:15–14:30 | $1,616.38 | $1,612.10 | -0.265% | DOWN |
| 01-01 14:00–14:15 | $1,620.06 | $1,616.38 | -0.227% | DOWN |
| 01-01 13:45–14:00 | $1,622.74 | $1,620.06 | -0.165% | DOWN |
| 01-01 13:30–13:45 | $1,622.10 | $1,622.74 | +0.040% | UP |
| 01-01 13:15–13:30 | $1,617.74 | $1,622.10 | +0.270% | UP |
| 01-01 13:00–13:15 | $1,613.25 | $1,617.74 | +0.278% | UP |
| 01-01 12:45–13:00 | $1,614.88 | $1,613.25 | -0.101% | DOWN |
| 01-01 12:30–12:45 | $1,612.64 | $1,614.88 | +0.139% | UP |

Updated 2027-01-01 14:35 UTC. Data: `data/kalshi/windows15.csv`.
