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

- Windows on record: 466 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 223 up / 243 down (48% up)
- Typical move last 24h: ±0.180%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-19 19:15–19:30 | $46,888.19 | $46,995.68 | +0.229% | UP |
| 12-19 19:00–19:15 | $46,821.77 | $46,888.19 | +0.142% | UP |
| 12-19 18:45–19:00 | $46,776.89 | $46,821.77 | +0.096% | UP |
| 12-19 18:30–18:45 | $46,699.38 | $46,776.89 | +0.166% | UP |
| 12-19 18:15–18:30 | $46,692.62 | $46,699.38 | +0.015% | UP |
| 12-19 18:00–18:15 | $46,794.43 | $46,692.62 | -0.218% | DOWN |
| 12-19 17:45–18:00 | $46,839.94 | $46,794.43 | -0.097% | DOWN |
| 12-19 17:30–17:45 | $46,760.32 | $46,839.94 | +0.170% | UP |

## ETH

- Windows on record: 466 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 238 up / 228 down (51% up)
- Typical move last 24h: ±0.234%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-19 19:15–19:30 | $1,546.67 | $1,548.91 | +0.145% | UP |
| 12-19 19:00–19:15 | $1,543.50 | $1,546.67 | +0.205% | UP |
| 12-19 18:45–19:00 | $1,539.24 | $1,543.50 | +0.277% | UP |
| 12-19 18:30–18:45 | $1,537.70 | $1,539.24 | +0.100% | UP |
| 12-19 18:15–18:30 | $1,536.32 | $1,537.70 | +0.090% | UP |
| 12-19 18:00–18:15 | $1,543.13 | $1,536.32 | -0.441% | DOWN |
| 12-19 17:45–18:00 | $1,543.94 | $1,543.13 | -0.052% | DOWN |
| 12-19 17:30–17:45 | $1,538.61 | $1,543.94 | +0.346% | UP |

Updated 2026-12-19 19:34 UTC. Data: `data/kalshi/windows15.csv`.
