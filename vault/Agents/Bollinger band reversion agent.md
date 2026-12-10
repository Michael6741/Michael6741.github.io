---
type: agent
family: "Mean reversion"
signal: "in"
paper_value: 8928.99
paper_return: -0.1071
last_365d_return: -0.2196
tests_passed: 1
smart: "no"
db_trades: 37890
db_win_rate: 0.548
updated: "2026-12-10 07:34 UTC"
tags: [agent, mean-reversion, in]
---
# Bollinger band reversion agent

> Written by the bot once per daily close. Paper money only; this agent never trades for the real bot.

**Rule:** Buys [[Bitcoin|BTC]] 2.5 standard deviations below its 20-day average, sells back at the average. Strategy note: [[Bollinger band reversion]]

## Right now (2026-12-09 close)
- Signal: **invested** (BTC 100%)
- Paper account: $8,928.99 from $10,000 (-10.7%) since 2026-12-03
- Same rules over the last 365 days, after costs: -22.0%, worst drop -40.1%, invested 19% of days

## What the research says
Notes about this agent: [[Strategy shootout (Dec 2026)]] · [[Lesson - Buying dips failed]] · [[Smarter agents]] · [[Trade database]] · [[Prediction market]]
Trade database: [[Findings - Bollinger band reversion]]
Lessons for mean reversion methods: [[Lesson - Fees eat fast trading]]

## Smarter version ([[Smarter agents]])
Its self-tuning version didn't clear the bar, so it keeps its original settings.
- Original, 2019 on: +4.2%/yr, Sharpe 0.30, worst drop -45.8%
- Self-tuning, 2019 on: +3.2%/yr, Sharpe 0.26, worst drop -31.2%

## What the [[Trade database]] says
- 37,890 simulated trades across all its settings and coins; 55% made money, median trade +1.0%
- Won 74% of trades started in a [[Bull market]] vs 46% in a [[Bear market]]
- Calm markets 63% vs wild markets 54% ([[Volatility]])
- Far above the [[50-day moving average]] 62% vs far below 52%
- Best setting by average trade (100+ trades, gains capped at 200%): `{"k": 3.0, "n": 50}` with no add-on, average +4.0%, 55% won, 236 trades

## Votes that made money
Each vote is one stretch holding a position, from buying to selling, after costs.
- Last 365 days: **2 of 3** made money (67%), average win +5.0%, average loss -4.0%
- Since 2019: **18 of 23** made money (78%), average win +7.4%, average loss -14.5%
- Live paper: 0 of 0 closed votes made money (one open since 2026-12-02)

## From the research ([[Strategy shootout (Dec 2026)]])
- Passed 1 of 6 tests · 2019-2026: +6.8%/yr, Sharpe 0.38, worst drop -45.8%

## Signal changes (memory)
| Close | Change | BTC price |
|---|---|---|
| 2026-12-02 | start → in | $58,868 |

Family: [[Mean reversion]] · Compare: [[Twin Trend]] · All agents: [[Agent leaderboard]] · Today: [[2026-12-09]]
