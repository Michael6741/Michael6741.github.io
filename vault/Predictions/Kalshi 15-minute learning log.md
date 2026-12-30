---
tags: [kalshi, predictions, generated]
---
# Kalshi 15-minute learning log

*Written by `bot/kalshi15_learn.py` every hour; hand edits are lost.* Paper only: nothing is ever bet.

How the 15-minute bot learns: every hour it records each pick its active rules made on new windows and how they turned out; it retires rules that lose; once a week it re-runs the [[Kalshi 15-minute simulations (Dec 2026)|simulation]] on all history so far, tries new rules next to the active ones, and switches on (at most 2 per coin) the ones that pass. New rules are on trial: a couple pass by luck every week.

Bar for anything beyond paper: 300+ picks, profit after fees, cautious range above zero, then Mikey decides.

## Rules now

| Coin | Rule | Status | Since | Picks | Won | Profit | Cautious/bet |
|---|---|---|---|---|---|---|---|
| BTC | Buy the side priced 97-99.5c after 11 minutes | retired | 2026-12-16 | 101 | 97% | P$-17.82 | -0.571 |
| BTC | Buy the side priced 25-40c after 11 minutes | retired | 2026-12-16 | 100 | 30% | P$-72.57 | -3.598 |
| BTC | Buy the side priced 92-97c after 12 minutes | retired | 2026-12-16 | 101 | 93% | P$-19.95 | -0.698 |
| ETH | Buy the side priced 85-92c after 7 minutes | retired | 2026-12-16 | 100 | 88% | P$-14.60 | -0.889 |
| ETH | Buy the side priced 97-99.5c after 11 minutes | retired | 2026-12-16 | 140 | 99% | P$-0.36 | -0.219 |
| ETH | Buy the side priced 92-97c after 12 minutes | retired | 2026-12-16 | 100 | 93% | P$-23.55 | -0.760 |
| ETH | Buy the side priced 99-99.5c after 12 minutes | retired | 2026-12-16 | 111 | 99% | P$-2.50 | -0.204 |

## Last 20 picks

| Window (UTC) | Coin | Rule | Pick | Price | Result | Profit |
|---|---|---|---|---|---|---|
| 12-29 05:30 | ETH | band:m12:99-99.5 | YES | 99c | down ✗ | P$-9.94 |
| 12-29 03:45 | ETH | band:m12:99-99.5 | NO | 99c | down ✓ | P$+0.09 |
| 12-29 02:15 | ETH | band:m12:99-99.5 | YES | 99c | up ✓ | P$+0.08 |
| 12-29 01:15 | ETH | band:m12:99-99.5 | NO | 99c | down ✓ | P$+0.05 |
| 12-28 22:30 | ETH | band:m12:99-99.5 | YES | 99c | up ✓ | P$+0.09 |
| 12-28 22:15 | ETH | band:m12:99-99.5 | NO | 99c | down ✓ | P$+0.05 |
| 12-28 21:00 | ETH | band:m12:99-99.5 | YES | 99c | up ✓ | P$+0.06 |
| 12-28 20:15 | ETH | band:m12:99-99.5 | YES | 99c | up ✓ | P$+0.06 |
| 12-28 10:45 | ETH | band:m12:99-99.5 | YES | 99c | up ✓ | P$+0.07 |
| 12-28 09:15 | ETH | band:m12:99-99.5 | YES | 99c | up ✓ | P$+0.08 |
| 12-28 08:45 | ETH | band:m12:99-99.5 | NO | 99c | down ✓ | P$+0.09 |
| 12-28 08:30 | ETH | band:m12:99-99.5 | YES | 99c | up ✓ | P$+0.06 |
| 12-27 23:45 | ETH | band:m12:99-99.5 | YES | 99c | up ✓ | P$+0.05 |
| 12-27 22:30 | ETH | band:m12:99-99.5 | NO | 99c | down ✓ | P$+0.06 |
| 12-27 20:15 | ETH | band:m12:99-99.5 | YES | 99c | up ✓ | P$+0.08 |
| 12-27 17:45 | ETH | band:m12:99-99.5 | YES | 99c | up ✓ | P$+0.06 |
| 12-27 13:00 | ETH | band:m12:99-99.5 | YES | 99c | up ✓ | P$+0.06 |
| 12-27 09:15 | ETH | band:m12:99-99.5 | YES | 99c | up ✓ | P$+0.08 |
| 12-27 08:15 | ETH | band:m12:99-99.5 | YES | 99c | up ✓ | P$+0.06 |
| 12-27 05:30 | ETH | band:m12:99-99.5 | YES | 99c | up ✓ | P$+0.08 |

## Changes

- 2026-12-30 · ETH · **nothing switched on**: (none) (1 rules passed, no more than the 1.4 that pass by luck alone)
- 2026-12-30 · BTC · **nothing switched on**: (none) (1 rules passed, no more than the 2.2 that pass by luck alone)
- 2026-12-29 · ETH · **retired**: Buy the side priced 99-99.5c after 12 minutes (losing after 111 picks (P$-2.50 after fees))
- 2026-12-23 · BTC · **retired**: Buy the side priced 25-40c after 11 minutes (losing after 100 picks (P$-72.57 after fees))
- 2026-12-23 · ETH · **retired**: Buy the side priced 92-97c after 12 minutes (losing after 100 picks (P$-23.55 after fees))
- 2026-12-23 · ETH · **nothing switched on**: (none) (2 rules passed, no more than the 4.6 that pass by luck alone)
- 2026-12-23 · BTC · **nothing switched on**: (none) (1 rules passed, no more than the 3.4 that pass by luck alone)
- 2026-12-23 · ETH · **retired**: Buy the side priced 97-99.5c after 11 minutes (losing after 140 picks (P$-0.36 after fees))
- 2026-12-22 · ETH · **retired**: Buy the side priced 85-92c after 7 minutes (losing after 100 picks (P$-14.60 after fees))
- 2026-12-22 · BTC · **retired**: Buy the side priced 92-97c after 12 minutes (losing after 100 picks (P$-20.29 after fees))
- 2026-12-20 · BTC · **retired**: Buy the side priced 97-99.5c after 11 minutes (losing after 101 picks (P$-17.82 after fees))
- 2026-12-16 · ETH · **switched on**: Buy the side priced 99-99.5c after 12 minutes (passed the 2026-12-16 re-test: test 135 bets, ROI +0.7%, cautious +0.065/bet; 2.6 rules pass by luck alone, so on trial)
- 2026-12-16 · ETH · **switched on**: Buy the side priced 85-92c after 7 minutes (passed the 2026-12-16 re-test: test 283 bets, ROI +4.4%, cautious +0.103/bet; 2.6 rules pass by luck alone, so on trial)
- 2026-12-16 · BTC · **nothing switched on**: (none) (2 rules passed, no more than the 4.4 that pass by luck alone)
- 2026-12-16 · BTC · **switched on**: Buy the side priced 25-40c after 11 minutes (passed the first simulation (2026-12-15); on trial)
- 2026-12-16 · ETH · **switched on**: Buy the side priced 97-99.5c after 11 minutes (passed the first simulation (2026-12-15); on trial)
- 2026-12-16 · BTC · **switched on**: Buy the side priced 97-99.5c after 11 minutes (passed the first simulation (2026-12-15); on trial)
- 2026-12-16 · ETH · **switched on**: Buy the side priced 92-97c after 12 minutes (passed the first simulation (2026-12-15); on trial)
- 2026-12-16 · BTC · **switched on**: Buy the side priced 92-97c after 12 minutes (passed the first simulation (2026-12-15); on trial)

## Weekly re-tests

- 2026-12-30 · BTC: 5637 windows, 1 of 172 rules passed (luck alone: 2.2), 0 switched on. Brier at minute 13: Kalshi 0.0692 vs our model 0.0801. Best in test: Volatility model beats Kalshi's ask by 10c+ at minute 12 (+31.2%, 511 bets); Volatility model beats Kalshi's ask by 5c+ at minute 11 (+21.8%, 903 bets); Buy the side priced 25-40c at minute 14 (+15.9%, 107 bets)
- 2026-12-30 · ETH: 5637 windows, 1 of 172 rules passed (luck alone: 1.4), 0 switched on. Brier at minute 13: Kalshi 0.0614 vs our model 0.0764. Best in test: Fade the price: 1.5 typical moves over/under target at minute 13, buy the other side if ask > 0.03 (+57.9%, 114 bets); Volatility model beats Kalshi's ask by 10c+ at minute 12 (+22.6%, 748 bets); Volatility model beats Kalshi's ask by 5c+ at minute 12 (+18.1%, 1277 bets)
- 2026-12-23 · BTC: 4969 windows, 1 of 214 rules passed (luck alone: 3.4), 0 switched on. Brier at minute 13: Kalshi 0.0684 vs our model 0.0795. Best in test: Volatility model beats Kalshi's ask by 5c+ at minute 14 (+36.4%, 947 bets); Volatility model beats Kalshi's ask by 5c+ at minute 11 (+29.7%, 792 bets); Volatility model beats Kalshi's ask by 10c+ at minute 12 (+21.5%, 464 bets)
- 2026-12-23 · ETH: 4969 windows, 2 of 214 rules passed (luck alone: 4.6), 0 switched on. Brier at minute 13: Kalshi 0.0619 vs our model 0.0773. Best in test: Buy the side priced 27-42c at minute 12 (+17.0%, 241 bets); Volatility model beats Kalshi's ask by 2c+ at minute 13 (+15.3%, 1379 bets); Volatility model beats Kalshi's ask by 5c+ at minute 1 (+14.5%, 185 bets)
- 2026-12-16 · BTC: 4301 windows, 2 of 221 rules passed (luck alone: 4.4), 0 switched on. Brier at minute 13: Kalshi 0.0674 vs our model 0.0781. Best in test: Volatility model beats Kalshi's ask by 5c+ at minute 14 (+40.9%, 830 bets); Buy the side priced 27-40c at minute 11 (+20.7%, 260 bets); Buy the side priced 27-42c at minute 11 (+16.9%, 297 bets)
- 2026-12-16 · ETH: 4301 windows, 9 of 221 rules passed (luck alone: 2.6), 2 switched on. Brier at minute 13: Kalshi 0.0621 vs our model 0.0766. Best in test: Buy the side priced 10-25c at minute 13 (+22.9%, 199 bets); Buy the side priced 60-75c at minute 13 (+6.0%, 161 bets); Buy the side priced 85-92c at minute 7 (+4.4%, 283 bets)

Updated 2026-12-30 16:13 UTC. Data: `data/kalshi/rules15.json`, `data/kalshi/picks15.csv`.
