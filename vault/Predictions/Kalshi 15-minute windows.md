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

- Windows on record: 1574 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 342 up / 330 down (51% up)
- Typical move last 24h: ±0.258%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-31 12:15–12:30 | $50,946.11 | $50,822.58 | -0.242% | DOWN |
| 12-31 12:00–12:15 | $50,995.42 | $50,946.11 | -0.097% | DOWN |
| 12-31 11:45–12:00 | $51,026.63 | $50,995.42 | -0.061% | DOWN |
| 12-31 11:30–11:45 | $50,966.10 | $51,026.63 | +0.119% | UP |
| 12-31 11:15–11:30 | $51,015.86 | $50,966.10 | -0.098% | DOWN |
| 12-31 11:00–11:15 | $50,831.62 | $51,015.86 | +0.362% | UP |
| 12-31 10:45–11:00 | $50,922.64 | $50,831.62 | -0.179% | DOWN |
| 12-31 10:30–10:45 | $50,736.76 | $50,922.64 | +0.366% | UP |

## ETH

- Windows on record: 1574 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 349 up / 323 down (52% up)
- Typical move last 24h: ±0.255%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-31 12:15–12:30 | $1,636.78 | $1,633.48 | -0.202% | DOWN |
| 12-31 12:00–12:15 | $1,639.80 | $1,636.78 | -0.184% | DOWN |
| 12-31 11:45–12:00 | $1,639.86 | $1,639.80 | -0.004% | DOWN |
| 12-31 11:30–11:45 | $1,637.62 | $1,639.86 | +0.137% | UP |
| 12-31 11:15–11:30 | $1,636.21 | $1,637.62 | +0.086% | UP |
| 12-31 11:00–11:15 | $1,631.40 | $1,636.21 | +0.295% | UP |
| 12-31 10:45–11:00 | $1,632.67 | $1,631.40 | -0.078% | DOWN |
| 12-31 10:30–10:45 | $1,630.59 | $1,632.67 | +0.128% | UP |

Updated 2026-12-31 12:34 UTC. Data: `data/kalshi/windows15.csv`.
