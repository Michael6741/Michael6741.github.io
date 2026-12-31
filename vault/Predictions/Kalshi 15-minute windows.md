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

- Windows on record: 1594 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 44 up (YES) / 52 down (NO)
- Last 7 days: 337 up / 335 down (50% up)
- Typical move last 24h: ±0.283%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-31 17:15–17:30 | $49,060.29 | $49,171.98 | +0.228% | UP |
| 12-31 17:00–17:15 | $49,068.55 | $49,060.29 | -0.017% | DOWN |
| 12-31 16:45–17:00 | $49,148.25 | $49,068.55 | -0.162% | DOWN |
| 12-31 16:30–16:45 | $49,189.89 | $49,148.25 | -0.085% | DOWN |
| 12-31 16:15–16:30 | $49,454.78 | $49,189.89 | -0.536% | DOWN |
| 12-31 16:00–16:15 | $49,650.35 | $49,454.78 | -0.394% | DOWN |
| 12-31 15:45–16:00 | $50,169.84 | $49,650.35 | -1.036% | DOWN |
| 12-31 15:30–15:45 | $50,431.19 | $50,169.84 | -0.518% | DOWN |

## ETH

- Windows on record: 1594 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 345 up / 327 down (51% up)
- Typical move last 24h: ±0.278%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-31 17:15–17:30 | $1,582.22 | $1,583.29 | +0.068% | UP |
| 12-31 17:00–17:15 | $1,585.42 | $1,582.22 | -0.202% | DOWN |
| 12-31 16:45–17:00 | $1,585.61 | $1,585.42 | -0.012% | DOWN |
| 12-31 16:30–16:45 | $1,585.64 | $1,585.61 | -0.002% | DOWN |
| 12-31 16:15–16:30 | $1,600.18 | $1,585.64 | -0.909% | DOWN |
| 12-31 16:00–16:15 | $1,609.47 | $1,600.18 | -0.577% | DOWN |
| 12-31 15:45–16:00 | $1,620.25 | $1,609.47 | -0.665% | DOWN |
| 12-31 15:30–15:45 | $1,630.24 | $1,620.25 | -0.613% | DOWN |

Updated 2026-12-31 17:33 UTC. Data: `data/kalshi/windows15.csv`.
