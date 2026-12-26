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

- Windows on record: 1058 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 54 up (YES) / 42 down (NO)
- Last 7 days: 349 up / 323 down (52% up)
- Typical move last 24h: ±0.198%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-26 01:15–01:30 | $49,804.20 | $49,971.66 | +0.336% | UP |
| 12-26 01:00–01:15 | $49,880.25 | $49,804.20 | -0.152% | DOWN |
| 12-26 00:45–01:00 | $49,887.34 | $49,880.25 | -0.014% | DOWN |
| 12-26 00:30–00:45 | $49,746.38 | $49,887.34 | +0.283% | UP |
| 12-26 00:15–00:30 | $49,721.60 | $49,746.38 | +0.050% | UP |
| 12-26 00:00–00:15 | $49,855.93 | $49,721.60 | -0.269% | DOWN |
| 12-25 23:45–00:00 | $49,931.02 | $49,855.93 | -0.150% | DOWN |
| 12-25 23:30–23:45 | $49,833.02 | $49,931.02 | +0.197% | UP |

## ETH

- Windows on record: 1058 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 359 up / 313 down (53% up)
- Typical move last 24h: ±0.220%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-26 01:15–01:30 | $1,584.65 | $1,589.98 | +0.336% | UP |
| 12-26 01:00–01:15 | $1,587.28 | $1,584.65 | -0.166% | DOWN |
| 12-26 00:45–01:00 | $1,587.30 | $1,587.28 | -0.001% | DOWN |
| 12-26 00:30–00:45 | $1,582.30 | $1,587.30 | +0.316% | UP |
| 12-26 00:15–00:30 | $1,582.34 | $1,582.30 | -0.003% | DOWN |
| 12-26 00:00–00:15 | $1,587.90 | $1,582.34 | -0.350% | DOWN |
| 12-25 23:45–00:00 | $1,589.97 | $1,587.90 | -0.130% | DOWN |
| 12-25 23:30–23:45 | $1,587.10 | $1,589.97 | +0.181% | UP |

Updated 2026-12-26 01:34 UTC. Data: `data/kalshi/windows15.csv`.
