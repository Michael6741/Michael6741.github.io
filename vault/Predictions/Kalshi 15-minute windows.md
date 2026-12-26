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

- Windows on record: 1052 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 55 up (YES) / 41 down (NO)
- Last 7 days: 348 up / 324 down (52% up)
- Typical move last 24h: ±0.200%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-25 23:45–00:00 | $49,931.02 | $49,855.93 | -0.150% | DOWN |
| 12-25 23:30–23:45 | $49,833.02 | $49,931.02 | +0.197% | UP |
| 12-25 23:15–23:30 | $49,980.88 | $49,833.02 | -0.296% | DOWN |
| 12-25 23:00–23:15 | $49,880.07 | $49,980.88 | +0.202% | UP |
| 12-25 22:45–23:00 | $49,843.13 | $49,880.07 | +0.074% | UP |
| 12-25 22:30–22:45 | $49,825.83 | $49,843.13 | +0.035% | UP |
| 12-25 22:15–22:30 | $50,066.85 | $49,825.83 | -0.481% | DOWN |
| 12-25 22:00–22:15 | $49,785.41 | $50,066.85 | +0.565% | UP |

## ETH

- Windows on record: 1052 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 53 up (YES) / 43 down (NO)
- Last 7 days: 359 up / 313 down (53% up)
- Typical move last 24h: ±0.220%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-25 23:45–00:00 | $1,589.97 | $1,587.90 | -0.130% | DOWN |
| 12-25 23:30–23:45 | $1,587.10 | $1,589.97 | +0.181% | UP |
| 12-25 23:15–23:30 | $1,592.52 | $1,587.10 | -0.340% | DOWN |
| 12-25 23:00–23:15 | $1,586.88 | $1,592.52 | +0.355% | UP |
| 12-25 22:45–23:00 | $1,590.21 | $1,586.88 | -0.209% | DOWN |
| 12-25 22:30–22:45 | $1,589.33 | $1,590.21 | +0.055% | UP |
| 12-25 22:15–22:30 | $1,599.59 | $1,589.33 | -0.641% | DOWN |
| 12-25 22:00–22:15 | $1,586.03 | $1,599.59 | +0.855% | UP |

Updated 2026-12-26 00:06 UTC. Data: `data/kalshi/windows15.csv`.
