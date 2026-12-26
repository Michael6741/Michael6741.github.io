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

- Windows on record: 1066 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 54 up (YES) / 42 down (NO)
- Last 7 days: 346 up / 326 down (51% up)
- Typical move last 24h: ±0.203%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-26 03:15–03:30 | $49,349.61 | $49,393.41 | +0.089% | UP |
| 12-26 03:00–03:15 | $49,506.96 | $49,349.61 | -0.318% | DOWN |
| 12-26 02:45–03:00 | $49,813.39 | $49,506.96 | -0.615% | DOWN |
| 12-26 02:30–02:45 | $50,011.06 | $49,813.39 | -0.395% | DOWN |
| 12-26 02:15–02:30 | $49,927.18 | $50,011.06 | +0.168% | UP |
| 12-26 02:00–02:15 | $49,967.40 | $49,927.18 | -0.081% | DOWN |
| 12-26 01:45–02:00 | $49,974.35 | $49,967.40 | -0.014% | DOWN |
| 12-26 01:30–01:45 | $49,971.66 | $49,974.35 | +0.005% | UP |

## ETH

- Windows on record: 1066 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 358 up / 314 down (53% up)
- Typical move last 24h: ±0.226%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-26 03:15–03:30 | $1,568.23 | $1,570.40 | +0.138% | UP |
| 12-26 03:00–03:15 | $1,570.91 | $1,568.23 | -0.171% | DOWN |
| 12-26 02:45–03:00 | $1,584.05 | $1,570.91 | -0.830% | DOWN |
| 12-26 02:30–02:45 | $1,587.91 | $1,584.05 | -0.243% | DOWN |
| 12-26 02:15–02:30 | $1,585.42 | $1,587.91 | +0.157% | UP |
| 12-26 02:00–02:15 | $1,589.24 | $1,585.42 | -0.240% | DOWN |
| 12-26 01:45–02:00 | $1,590.68 | $1,589.24 | -0.090% | DOWN |
| 12-26 01:30–01:45 | $1,589.98 | $1,590.68 | +0.044% | UP |

Updated 2026-12-26 03:34 UTC. Data: `data/kalshi/windows15.csv`.
