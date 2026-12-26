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

- Windows on record: 1054 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 55 up (YES) / 41 down (NO)
- Last 7 days: 349 up / 323 down (52% up)
- Typical move last 24h: ±0.200%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-26 00:15–00:30 | $49,721.60 | $49,746.38 | +0.050% | UP |
| 12-26 00:00–00:15 | $49,855.93 | $49,721.60 | -0.269% | DOWN |
| 12-25 23:45–00:00 | $49,931.02 | $49,855.93 | -0.150% | DOWN |
| 12-25 23:30–23:45 | $49,833.02 | $49,931.02 | +0.197% | UP |
| 12-25 23:15–23:30 | $49,980.88 | $49,833.02 | -0.296% | DOWN |
| 12-25 23:00–23:15 | $49,880.07 | $49,980.88 | +0.202% | UP |
| 12-25 22:45–23:00 | $49,843.13 | $49,880.07 | +0.074% | UP |
| 12-25 22:30–22:45 | $49,825.83 | $49,843.13 | +0.035% | UP |

## ETH

- Windows on record: 1054 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 52 up (YES) / 44 down (NO)
- Last 7 days: 359 up / 313 down (53% up)
- Typical move last 24h: ±0.220%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-26 00:15–00:30 | $1,582.34 | $1,582.30 | -0.003% | DOWN |
| 12-26 00:00–00:15 | $1,587.90 | $1,582.34 | -0.350% | DOWN |
| 12-25 23:45–00:00 | $1,589.97 | $1,587.90 | -0.130% | DOWN |
| 12-25 23:30–23:45 | $1,587.10 | $1,589.97 | +0.181% | UP |
| 12-25 23:15–23:30 | $1,592.52 | $1,587.10 | -0.340% | DOWN |
| 12-25 23:00–23:15 | $1,586.88 | $1,592.52 | +0.355% | UP |
| 12-25 22:45–23:00 | $1,590.21 | $1,586.88 | -0.209% | DOWN |
| 12-25 22:30–22:45 | $1,589.33 | $1,590.21 | +0.055% | UP |

Updated 2026-12-26 00:34 UTC. Data: `data/kalshi/windows15.csv`.
