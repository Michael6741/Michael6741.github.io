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

- Windows on record: 1242 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 347 up / 325 down (52% up)
- Typical move last 24h: ±0.156%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-27 23:15–23:30 | $49,180.96 | $49,097.17 | -0.170% | DOWN |
| 12-27 23:00–23:15 | $49,544.61 | $49,180.96 | -0.734% | DOWN |
| 12-27 22:45–23:00 | $49,389.35 | $49,544.61 | +0.314% | UP |
| 12-27 22:30–22:45 | $49,606.59 | $49,389.35 | -0.438% | DOWN |
| 12-27 22:15–22:30 | $49,804.65 | $49,606.59 | -0.398% | DOWN |
| 12-27 22:00–22:15 | $49,627.52 | $49,804.65 | +0.357% | UP |
| 12-27 21:45–22:00 | $49,545.01 | $49,627.52 | +0.167% | UP |
| 12-27 21:30–21:45 | $49,654.91 | $49,545.01 | -0.221% | DOWN |

## ETH

- Windows on record: 1242 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 52 up (YES) / 44 down (NO)
- Last 7 days: 358 up / 314 down (53% up)
- Typical move last 24h: ±0.162%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-27 23:15–23:30 | $1,574.85 | $1,572.68 | -0.138% | DOWN |
| 12-27 23:00–23:15 | $1,586.06 | $1,574.85 | -0.707% | DOWN |
| 12-27 22:45–23:00 | $1,579.53 | $1,586.06 | +0.413% | UP |
| 12-27 22:30–22:45 | $1,584.74 | $1,579.53 | -0.329% | DOWN |
| 12-27 22:15–22:30 | $1,591.07 | $1,584.74 | -0.398% | DOWN |
| 12-27 22:00–22:15 | $1,584.41 | $1,591.07 | +0.420% | UP |
| 12-27 21:45–22:00 | $1,582.91 | $1,584.41 | +0.095% | UP |
| 12-27 21:30–21:45 | $1,587.38 | $1,582.91 | -0.282% | DOWN |

Updated 2026-12-27 23:33 UTC. Data: `data/kalshi/windows15.csv`.
