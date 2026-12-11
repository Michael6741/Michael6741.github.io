---
type: agent
family: "Calendar"
signal: "out"
paper_value: 10000.0
paper_return: 0.0000
last_365d_return: 0.0000
tests_passed: 5
smart: "no"
db_trades: 18597
db_win_rate: 0.241
updated: "2026-12-11 00:33 UTC"
tags: [agent, calendar, out]
---
# Halving cycle agent

> Written by the bot once per daily close. Paper money only; this agent never trades for the real bot.

**Rule:** Holds [[Bitcoin|BTC]] from a year before to a year after each halving. Strategy note: [[Halving cycle]]

## Right now (2026-12-10 close)
- Signal: **in cash** (all cash)
- Paper account: $10,000.00 from $10,000 (+0.0%) since 2026-12-03
- Same rules over the last 365 days, after costs: +0.0%, worst drop +0.0%, invested 0% of days

## What the research says
Notes about this agent: [[Strategy shootout (Dec 2026)]] · [[Halving cycle as a filter]] · [[Smarter agents]] · [[Trade database]] · [[Prediction market]]
Trade database: [[Findings - Halving cycle]]
Lessons for calendar methods: [[Lesson - Calendar effects are noise]] · [[Lesson - Few independent cases]]

## Smarter version ([[Smarter agents]])
Its self-tuning version didn't clear the bar, so it keeps its original settings.
- Original, 2019 on: +48.8%/yr, Sharpe 1.10, worst drop -61.4%
- Self-tuning, 2019 on: +14.9%/yr, Sharpe 0.66, worst drop -46.4%

## What the [[Trade database]] says
- 18,597 simulated trades across all its settings and coins; 24% made money, median trade -2.4%
- Won 31% of trades started in a [[Bull market]] vs 11% in a [[Bear market]]
- Calm markets 34% vs wild markets 21% ([[Volatility]])
- Far above the [[50-day moving average]] 24% vs far below 14%
- Best setting by average trade (100+ trades, gains capped at 200%): `{"after": 365, "before": 180}` with only above the 200-day average, average +11.0%, 19% won, 549 trades

## Votes that made money
Each vote is one stretch holding a position, from buying to selling, after costs.
- Last 365 days: no completed votes
- Since 2019: **2 of 2** made money (100%), average win +425.5%
- Live paper: 0 of 0 closed votes made money

## From the research ([[Strategy shootout (Dec 2026)]])
- Passed 5 of 6 tests · 2019-2026: +53.1%/yr, Sharpe 1.14, worst drop -61.5%

## Signal changes (memory)
| Close | Change | BTC price |
|---|---|---|
| 2026-12-02 | start → out | $58,868 |

Family: [[Seasonality]] · Compare: [[Twin Trend]] · All agents: [[Agent leaderboard]] · Today: [[2026-12-10]]
