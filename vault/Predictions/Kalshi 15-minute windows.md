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

- Windows on record: 1234 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 347 up / 325 down (52% up)
- Typical move last 24h: ±0.135%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-27 21:15–21:30 | $49,798.03 | $49,654.91 | -0.287% | DOWN |
| 12-27 21:00–21:15 | $49,718.88 | $49,798.03 | +0.159% | UP |
| 12-27 20:45–21:00 | $49,938.80 | $49,718.88 | -0.440% | DOWN |
| 12-27 20:30–20:45 | $50,231.15 | $49,938.80 | -0.582% | DOWN |
| 12-27 20:15–20:30 | $50,053.56 | $50,231.15 | +0.355% | UP |
| 12-27 20:00–20:15 | $50,173.36 | $50,053.56 | -0.239% | DOWN |
| 12-27 19:45–20:00 | $50,135.30 | $50,173.36 | +0.076% | UP |
| 12-27 19:30–19:45 | $50,199.94 | $50,135.30 | -0.129% | DOWN |

## ETH

- Windows on record: 1234 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 55 up (YES) / 41 down (NO)
- Last 7 days: 359 up / 313 down (53% up)
- Typical move last 24h: ±0.144%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-27 21:15–21:30 | $1,589.99 | $1,587.38 | -0.164% | DOWN |
| 12-27 21:00–21:15 | $1,588.18 | $1,589.99 | +0.114% | UP |
| 12-27 20:45–21:00 | $1,598.26 | $1,588.18 | -0.631% | DOWN |
| 12-27 20:30–20:45 | $1,607.32 | $1,598.26 | -0.564% | DOWN |
| 12-27 20:15–20:30 | $1,603.48 | $1,607.32 | +0.239% | UP |
| 12-27 20:00–20:15 | $1,606.60 | $1,603.48 | -0.194% | DOWN |
| 12-27 19:45–20:00 | $1,606.67 | $1,606.60 | -0.004% | DOWN |
| 12-27 19:30–19:45 | $1,608.95 | $1,606.67 | -0.142% | DOWN |

Updated 2026-12-27 21:33 UTC. Data: `data/kalshi/windows15.csv`.
