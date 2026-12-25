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

- Windows on record: 1030 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 52 up (YES) / 44 down (NO)
- Last 7 days: 346 up / 326 down (51% up)
- Typical move last 24h: ±0.230%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-25 18:15–18:30 | $49,346.81 | $49,447.76 | +0.205% | UP |
| 12-25 18:00–18:15 | $49,365.76 | $49,346.81 | -0.038% | DOWN |
| 12-25 17:45–18:00 | $49,322.85 | $49,365.76 | +0.087% | UP |
| 12-25 17:30–17:45 | $49,427.77 | $49,322.85 | -0.212% | DOWN |
| 12-25 17:15–17:30 | $49,478.93 | $49,427.77 | -0.103% | DOWN |
| 12-25 17:00–17:15 | $49,525.70 | $49,478.93 | -0.094% | DOWN |
| 12-25 16:45–17:00 | $49,352.64 | $49,525.70 | +0.351% | UP |
| 12-25 16:30–16:45 | $49,392.97 | $49,352.64 | -0.082% | DOWN |

## ETH

- Windows on record: 1030 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 52 up (YES) / 44 down (NO)
- Last 7 days: 357 up / 315 down (53% up)
- Typical move last 24h: ±0.233%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-25 18:15–18:30 | $1,569.97 | $1,575.29 | +0.339% | UP |
| 12-25 18:00–18:15 | $1,569.72 | $1,569.97 | +0.016% | UP |
| 12-25 17:45–18:00 | $1,567.38 | $1,569.72 | +0.149% | UP |
| 12-25 17:30–17:45 | $1,569.82 | $1,567.38 | -0.155% | DOWN |
| 12-25 17:15–17:30 | $1,571.44 | $1,569.82 | -0.103% | DOWN |
| 12-25 17:00–17:15 | $1,577.80 | $1,571.44 | -0.403% | DOWN |
| 12-25 16:45–17:00 | $1,574.10 | $1,577.80 | +0.235% | UP |
| 12-25 16:30–16:45 | $1,575.38 | $1,574.10 | -0.081% | DOWN |

Updated 2026-12-25 18:34 UTC. Data: `data/kalshi/windows15.csv`.
