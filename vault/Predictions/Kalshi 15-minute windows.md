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

- Windows on record: 1062 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 53 up (YES) / 43 down (NO)
- Last 7 days: 349 up / 323 down (52% up)
- Typical move last 24h: ±0.194%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-26 02:15–02:30 | $49,927.18 | $50,011.06 | +0.168% | UP |
| 12-26 02:00–02:15 | $49,967.40 | $49,927.18 | -0.081% | DOWN |
| 12-26 01:45–02:00 | $49,974.35 | $49,967.40 | -0.014% | DOWN |
| 12-26 01:30–01:45 | $49,971.66 | $49,974.35 | +0.005% | UP |
| 12-26 01:15–01:30 | $49,804.20 | $49,971.66 | +0.336% | UP |
| 12-26 01:00–01:15 | $49,880.25 | $49,804.20 | -0.152% | DOWN |
| 12-26 00:45–01:00 | $49,887.34 | $49,880.25 | -0.014% | DOWN |
| 12-26 00:30–00:45 | $49,746.38 | $49,887.34 | +0.283% | UP |

## ETH

- Windows on record: 1062 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 360 up / 312 down (54% up)
- Typical move last 24h: ±0.219%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-26 02:15–02:30 | $1,585.42 | $1,587.91 | +0.157% | UP |
| 12-26 02:00–02:15 | $1,589.24 | $1,585.42 | -0.240% | DOWN |
| 12-26 01:45–02:00 | $1,590.68 | $1,589.24 | -0.090% | DOWN |
| 12-26 01:30–01:45 | $1,589.98 | $1,590.68 | +0.044% | UP |
| 12-26 01:15–01:30 | $1,584.65 | $1,589.98 | +0.336% | UP |
| 12-26 01:00–01:15 | $1,587.28 | $1,584.65 | -0.166% | DOWN |
| 12-26 00:45–01:00 | $1,587.30 | $1,587.28 | -0.001% | DOWN |
| 12-26 00:30–00:45 | $1,582.30 | $1,587.30 | +0.316% | UP |

Updated 2026-12-26 02:35 UTC. Data: `data/kalshi/windows15.csv`.
