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

- Windows on record: 1590 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 44 up (YES) / 52 down (NO)
- Last 7 days: 339 up / 333 down (50% up)
- Typical move last 24h: ±0.287%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-31 16:15–16:30 | $49,454.78 | $49,189.89 | -0.536% | DOWN |
| 12-31 16:00–16:15 | $49,650.35 | $49,454.78 | -0.394% | DOWN |
| 12-31 15:45–16:00 | $50,169.84 | $49,650.35 | -1.036% | DOWN |
| 12-31 15:30–15:45 | $50,431.19 | $50,169.84 | -0.518% | DOWN |
| 12-31 15:15–15:30 | $50,396.86 | $50,431.19 | +0.068% | UP |
| 12-31 15:00–15:15 | $50,633.05 | $50,396.86 | -0.467% | DOWN |
| 12-31 14:45–15:00 | $50,904.32 | $50,633.05 | -0.533% | DOWN |
| 12-31 14:30–14:45 | $50,702.97 | $50,904.32 | +0.397% | UP |

## ETH

- Windows on record: 1590 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 346 up / 326 down (51% up)
- Typical move last 24h: ±0.281%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-31 16:15–16:30 | $1,600.18 | $1,585.64 | -0.909% | DOWN |
| 12-31 16:00–16:15 | $1,609.47 | $1,600.18 | -0.577% | DOWN |
| 12-31 15:45–16:00 | $1,620.25 | $1,609.47 | -0.665% | DOWN |
| 12-31 15:30–15:45 | $1,630.24 | $1,620.25 | -0.613% | DOWN |
| 12-31 15:15–15:30 | $1,626.85 | $1,630.24 | +0.208% | UP |
| 12-31 15:00–15:15 | $1,631.84 | $1,626.85 | -0.306% | DOWN |
| 12-31 14:45–15:00 | $1,641.45 | $1,631.84 | -0.586% | DOWN |
| 12-31 14:30–14:45 | $1,640.02 | $1,641.45 | +0.087% | UP |

Updated 2026-12-31 16:33 UTC. Data: `data/kalshi/windows15.csv`.
