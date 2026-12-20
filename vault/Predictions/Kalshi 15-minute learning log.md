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
| BTC | Buy the side priced 97-99.5c after 11 minutes | active | 2026-12-16 | 85 | 96% | P$-19.94 | -0.708 |
| BTC | Buy the side priced 25-40c after 11 minutes | active | 2026-12-16 | 57 | 28% | P$-81.40 | -4.792 |
| BTC | Buy the side priced 92-97c after 12 minutes | active | 2026-12-16 | 58 | 91% | P$-21.69 | -1.239 |
| ETH | Buy the side priced 85-92c after 7 minutes | active | 2026-12-16 | 59 | 86% | P$-17.72 | -1.299 |
| ETH | Buy the side priced 97-99.5c after 11 minutes | active | 2026-12-16 | 76 | 99% | P$+0.34 | -0.268 |
| ETH | Buy the side priced 92-97c after 12 minutes | active | 2026-12-16 | 58 | 90% | P$-33.87 | -1.454 |
| ETH | Buy the side priced 99-99.5c after 12 minutes | active | 2026-12-16 | 32 | 100% | P$+2.12 | +0.062 |

## Last 20 picks

| Window (UTC) | Coin | Rule | Pick | Price | Result | Profit |
|---|---|---|---|---|---|---|
| 12-20 04:15 | ETH | band:m12:92-97 | YES | 96c | up ✓ | P$+0.34 |
| 12-20 04:15 | ETH | band:m11:97-99.5 | YES | 97c | up ✓ | P$+0.26 |
| 12-20 04:00 | ETH | band:m12:92-97 | NO | 96c | down ✓ | P$+0.37 |
| 12-20 04:00 | BTC | band:m12:92-97 | NO | 94c | down ✓ | P$+0.51 |
| 12-20 03:30 | ETH | band:m11:97-99.5 | YES | 98c | up ✓ | P$+0.17 |
| 12-20 02:45 | BTC | band:m12:92-97 | NO | 97c | down ✓ | P$+0.30 |
| 12-20 02:15 | ETH | band:m7:85-92 | NO | 90c | down ✓ | P$+1.03 |
| 12-20 02:15 | ETH | band:m11:97-99.5 | NO | 99c | down ✓ | P$+0.06 |
| 12-20 02:00 | ETH | band:m12:99-99.5 | NO | 99c | down ✓ | P$+0.06 |
| 12-20 02:00 | ETH | band:m11:97-99.5 | NO | 99c | down ✓ | P$+0.05 |
| 12-20 02:00 | BTC | band:m11:97-99.5 | NO | 99c | down ✓ | P$+0.05 |
| 12-20 01:30 | ETH | band:m12:99-99.5 | YES | 99c | up ✓ | P$+0.07 |
| 12-20 01:30 | BTC | band:m11:97-99.5 | YES | 99c | up ✓ | P$+0.06 |
| 12-20 01:00 | BTC | band:m11:25-40 | NO | 28c | up ✗ | P$-10.30 |
| 12-20 00:45 | ETH | band:m12:99-99.5 | NO | 99c | down ✓ | P$+0.06 |
| 12-20 00:45 | BTC | band:m12:92-97 | NO | 97c | down ✓ | P$+0.30 |
| 12-20 00:45 | BTC | band:m11:97-99.5 | NO | 98c | down ✓ | P$+0.19 |
| 12-20 00:30 | ETH | band:m7:85-92 | YES | 87c | up ✓ | P$+1.34 |
| 12-20 00:30 | BTC | band:m11:97-99.5 | YES | 99c | up ✓ | P$+0.11 |
| 12-20 00:15 | BTC | band:m11:25-40 | YES | 28c | down ✗ | P$-10.30 |

## Changes

- 2026-12-16 · ETH · **switched on**: Buy the side priced 99-99.5c after 12 minutes (passed the 2026-12-16 re-test: test 135 bets, ROI +0.7%, cautious +0.065/bet; 2.6 rules pass by luck alone, so on trial)
- 2026-12-16 · ETH · **switched on**: Buy the side priced 85-92c after 7 minutes (passed the 2026-12-16 re-test: test 283 bets, ROI +4.4%, cautious +0.103/bet; 2.6 rules pass by luck alone, so on trial)
- 2026-12-16 · BTC · **nothing switched on**: (none) (2 rules passed, no more than the 4.4 that pass by luck alone)
- 2026-12-16 · BTC · **switched on**: Buy the side priced 25-40c after 11 minutes (passed the first simulation (2026-12-15); on trial)
- 2026-12-16 · ETH · **switched on**: Buy the side priced 97-99.5c after 11 minutes (passed the first simulation (2026-12-15); on trial)
- 2026-12-16 · BTC · **switched on**: Buy the side priced 97-99.5c after 11 minutes (passed the first simulation (2026-12-15); on trial)
- 2026-12-16 · ETH · **switched on**: Buy the side priced 92-97c after 12 minutes (passed the first simulation (2026-12-15); on trial)
- 2026-12-16 · BTC · **switched on**: Buy the side priced 92-97c after 12 minutes (passed the first simulation (2026-12-15); on trial)

## Weekly re-tests

- 2026-12-16 · BTC: 4301 windows, 2 of 221 rules passed (luck alone: 4.4), 0 switched on. Brier at minute 13: Kalshi 0.0674 vs our model 0.0781. Best in test: Volatility model beats Kalshi's ask by 5c+ at minute 14 (+40.9%, 830 bets); Buy the side priced 27-40c at minute 11 (+20.7%, 260 bets); Buy the side priced 27-42c at minute 11 (+16.9%, 297 bets)
- 2026-12-16 · ETH: 4301 windows, 9 of 221 rules passed (luck alone: 2.6), 2 switched on. Brier at minute 13: Kalshi 0.0621 vs our model 0.0766. Best in test: Buy the side priced 10-25c at minute 13 (+22.9%, 199 bets); Buy the side priced 60-75c at minute 13 (+6.0%, 161 bets); Buy the side priced 85-92c at minute 7 (+4.4%, 283 bets)

Updated 2026-12-20 04:34 UTC. Data: `data/kalshi/rules15.json`, `data/kalshi/picks15.csv`.
