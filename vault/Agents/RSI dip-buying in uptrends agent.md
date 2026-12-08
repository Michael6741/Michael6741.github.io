---
type: agent
family: "Mean reversion"
signal: "out"
paper_value: 10000.0
paper_return: 0.0000
last_365d_return: -0.0855
tests_passed: 1
smart: "no"
db_trades: 52668
db_win_rate: 0.552
updated: "2026-12-08 06:32 UTC"
tags: [agent, mean-reversion, out]
---
# RSI dip-buying in uptrends agent

> Written by the bot once per daily close. Paper money only; this agent never trades for the real bot.

**Rule:** Buys [[Bitcoin|BTC]] when 14-day RSI drops below 40 while above its 200-day average; sells when RSI tops 70. Strategy note: [[RSI dip-buying in uptrends]]

## Right now (2026-12-07 close)
- Signal: **in cash** (all cash)
- Paper account: $10,000.00 from $10,000 (+0.0%) since 2026-12-03
- Same rules over the last 365 days, after costs: -8.6%, worst drop -11.4%, invested 4% of days

## What the research says
Notes about this agent: [[Strategy shootout (Dec 2026)]] · [[Lesson - Buying dips failed]] · [[Smarter agents]] · [[Trade database]] · [[Prediction market]]
Trade database: [[Findings - RSI dip-buying in uptrends]]
Lessons for mean reversion methods: [[Lesson - Fees eat fast trading]]

## Smarter version ([[Smarter agents]])
Its self-tuning version didn't clear the bar, so it keeps its original settings.
- Original, 2019 on: -4.5%/yr, Sharpe -0.13, worst drop -58.2%
- Self-tuning, 2019 on: -6.6%/yr, Sharpe -0.44, worst drop -53.0%

## What the [[Trade database]] says
- 52,668 simulated trades across all its settings and coins; 55% made money, median trade +0.7%
- Won 69% of trades started in a [[Bull market]] vs 38% in a [[Bear market]]
- Calm markets 60% vs wild markets 54% ([[Volatility]])
- Far above the [[50-day moving average]] 63% vs far below 40%
- Best setting by average trade (100+ trades, gains capped at 200%): `{"buy": 10, "n": 2}` with no add-on, average +0.0%, 59% won, 1461 trades

## Votes that made money
Each vote is one stretch holding a position, from buying to selling, after costs.
- Last 365 days: **0 of 1** made money (0%), average loss -8.6%
- Since 2019: **6 of 17** made money (35%), average win +16.3%, average loss -10.4%
- Live paper: 0 of 0 closed votes made money

## From the research ([[Strategy shootout (Dec 2026)]])
- Passed 1 of 6 tests · 2019-2026: -3.6%/yr, Sharpe -0.08, worst drop -58.2%

## Signal changes (memory)
| Close | Change | BTC price |
|---|---|---|
| 2026-12-02 | start → out | $58,868 |

Family: [[Mean reversion]] · Compare: [[Twin Trend]] · All agents: [[Agent leaderboard]] · Today: [[2026-12-07]]
