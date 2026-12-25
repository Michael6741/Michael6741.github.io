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

- Windows on record: 1026 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 346 up / 326 down (51% up)
- Typical move last 24h: ±0.247%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-25 17:15–17:30 | $49,478.93 | $49,427.77 | -0.103% | DOWN |
| 12-25 17:00–17:15 | $49,525.70 | $49,478.93 | -0.094% | DOWN |
| 12-25 16:45–17:00 | $49,352.64 | $49,525.70 | +0.351% | UP |
| 12-25 16:30–16:45 | $49,392.97 | $49,352.64 | -0.082% | DOWN |
| 12-25 16:15–16:30 | $49,397.21 | $49,392.97 | -0.009% | DOWN |
| 12-25 16:00–16:15 | $49,431.05 | $49,397.21 | -0.069% | DOWN |
| 12-25 15:45–16:00 | $49,215.51 | $49,431.05 | +0.438% | UP |
| 12-25 15:30–15:45 | $49,288.97 | $49,215.51 | -0.149% | DOWN |

## ETH

- Windows on record: 1026 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 356 up / 316 down (53% up)
- Typical move last 24h: ±0.244%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-25 17:15–17:30 | $1,571.44 | $1,569.82 | -0.103% | DOWN |
| 12-25 17:00–17:15 | $1,577.80 | $1,571.44 | -0.403% | DOWN |
| 12-25 16:45–17:00 | $1,574.10 | $1,577.80 | +0.235% | UP |
| 12-25 16:30–16:45 | $1,575.38 | $1,574.10 | -0.081% | DOWN |
| 12-25 16:15–16:30 | $1,573.41 | $1,575.38 | +0.125% | UP |
| 12-25 16:00–16:15 | $1,573.16 | $1,573.41 | +0.016% | UP |
| 12-25 15:45–16:00 | $1,565.73 | $1,573.16 | +0.474% | UP |
| 12-25 15:30–15:45 | $1,568.57 | $1,565.73 | -0.181% | DOWN |

Updated 2026-12-25 17:33 UTC. Data: `data/kalshi/windows15.csv`.
