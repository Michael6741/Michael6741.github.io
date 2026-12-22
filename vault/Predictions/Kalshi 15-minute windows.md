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

- Windows on record: 678 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 43 up (YES) / 53 down (NO)
- Last 7 days: 321 up / 351 down (48% up)
- Typical move last 24h: ±0.184%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-22 00:15–00:30 | $44,930.65 | $45,017.71 | +0.194% | UP |
| 12-22 00:00–00:15 | $44,982.88 | $44,930.65 | -0.116% | DOWN |
| 12-21 23:45–00:00 | $44,936.45 | $44,982.88 | +0.103% | UP |
| 12-21 23:30–23:45 | $44,887.71 | $44,936.45 | +0.109% | UP |
| 12-21 23:15–23:30 | $44,960.58 | $44,887.71 | -0.162% | DOWN |
| 12-21 23:00–23:15 | $45,064.27 | $44,960.58 | -0.230% | DOWN |
| 12-21 22:45–23:00 | $45,069.48 | $45,064.27 | -0.012% | DOWN |
| 12-21 22:30–22:45 | $44,943.93 | $45,069.48 | +0.279% | UP |

## ETH

- Windows on record: 678 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 350 up / 322 down (52% up)
- Typical move last 24h: ±0.213%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-22 00:15–00:30 | $1,482.65 | $1,485.75 | +0.209% | UP |
| 12-22 00:00–00:15 | $1,485.76 | $1,482.65 | -0.209% | DOWN |
| 12-21 23:45–00:00 | $1,483.42 | $1,485.76 | +0.158% | UP |
| 12-21 23:30–23:45 | $1,480.44 | $1,483.42 | +0.201% | UP |
| 12-21 23:15–23:30 | $1,478.99 | $1,480.44 | +0.098% | UP |
| 12-21 23:00–23:15 | $1,483.30 | $1,478.99 | -0.291% | DOWN |
| 12-21 22:45–23:00 | $1,486.47 | $1,483.30 | -0.213% | DOWN |
| 12-21 22:30–22:45 | $1,483.10 | $1,486.47 | +0.227% | UP |

Updated 2026-12-22 00:33 UTC. Data: `data/kalshi/windows15.csv`.
