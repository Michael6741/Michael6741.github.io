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

- Windows on record: 1238 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 347 up / 325 down (52% up)
- Typical move last 24h: ±0.142%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-27 22:15–22:30 | $49,804.65 | $49,606.59 | -0.398% | DOWN |
| 12-27 22:00–22:15 | $49,627.52 | $49,804.65 | +0.357% | UP |
| 12-27 21:45–22:00 | $49,545.01 | $49,627.52 | +0.167% | UP |
| 12-27 21:30–21:45 | $49,654.91 | $49,545.01 | -0.221% | DOWN |
| 12-27 21:15–21:30 | $49,798.03 | $49,654.91 | -0.287% | DOWN |
| 12-27 21:00–21:15 | $49,718.88 | $49,798.03 | +0.159% | UP |
| 12-27 20:45–21:00 | $49,938.80 | $49,718.88 | -0.440% | DOWN |
| 12-27 20:30–20:45 | $50,231.15 | $49,938.80 | -0.582% | DOWN |

## ETH

- Windows on record: 1238 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 54 up (YES) / 42 down (NO)
- Last 7 days: 359 up / 313 down (53% up)
- Typical move last 24h: ±0.151%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-27 22:15–22:30 | $1,591.07 | $1,584.74 | -0.398% | DOWN |
| 12-27 22:00–22:15 | $1,584.41 | $1,591.07 | +0.420% | UP |
| 12-27 21:45–22:00 | $1,582.91 | $1,584.41 | +0.095% | UP |
| 12-27 21:30–21:45 | $1,587.38 | $1,582.91 | -0.282% | DOWN |
| 12-27 21:15–21:30 | $1,589.99 | $1,587.38 | -0.164% | DOWN |
| 12-27 21:00–21:15 | $1,588.18 | $1,589.99 | +0.114% | UP |
| 12-27 20:45–21:00 | $1,598.26 | $1,588.18 | -0.631% | DOWN |
| 12-27 20:30–20:45 | $1,607.32 | $1,598.26 | -0.564% | DOWN |

Updated 2026-12-27 22:33 UTC. Data: `data/kalshi/windows15.csv`.
