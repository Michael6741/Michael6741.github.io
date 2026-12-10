---
type: agent
family: "Calendar"
signal: "in"
paper_value: 8963.22
paper_return: -0.1037
last_365d_return: -0.5091
tests_passed: 4
smart: "no"
db_trades: 47804
db_win_rate: 0.476
updated: "2026-12-10 06:34 UTC"
tags: [agent, calendar, in]
---
# Turn of the month agent

> Written by the bot once per daily close. Paper money only; this agent never trades for the real bot.

**Rule:** Holds [[Bitcoin|BTC]] in the first and last 10 days of each month. Strategy note: [[Turn of the month]]

## Right now (2026-12-08 close)
- Signal: **invested** (BTC 100%)
- Paper account: $8,963.22 from $10,000 (-10.4%) since 2026-12-03
- Same rules over the last 365 days, after costs: -50.9%, worst drop -58.4%, invested 66% of days

## What the research says
Notes about this agent: [[Strategy shootout (Dec 2026)]] · [[Lesson - Calendar effects are noise]] · [[Smarter agents]] · [[Trade database]] · [[Prediction market]]
Trade database: [[Findings - Turn of the month]]
Lessons for calendar methods: [[Lesson - Few independent cases]]

## Smarter version ([[Smarter agents]])
Its self-tuning version didn't clear the bar, so it keeps its original settings.
- Original, 2019 on: +32.6%/yr, Sharpe 0.83, worst drop -55.6%
- Self-tuning, 2019 on: +5.8%/yr, Sharpe 0.34, worst drop -59.3%

## What the [[Trade database]] says
- 47,804 simulated trades across all its settings and coins; 48% made money, median trade -0.4%
- Won 60% of trades started in a [[Bull market]] vs 35% in a [[Bear market]]
- Calm markets 50% vs wild markets 49% ([[Volatility]])
- Far above the [[50-day moving average]] 54% vs far below 48%
- Best setting by average trade (100+ trades, gains capped at 200%): `{"k": 10}` with no add-on, average +3.4%, 46% won, 3102 trades

## Votes that made money
Each vote is one stretch holding a position, from buying to selling, after costs.
- Last 365 days: **5 of 11** made money (45%), average win +4.2%, average loss -10.7%
- Since 2019: **52 of 94** made money (55%), average win +12.5%, average loss -7.8%
- Live paper: 0 of 0 closed votes made money (one open since 2026-12-02)

## From the research ([[Strategy shootout (Dec 2026)]])
- Passed 4 of 6 tests · 2019-2026: +43.0%/yr, Sharpe 0.98, worst drop -55.6%

## Signal changes (memory)
| Close | Change | BTC price |
|---|---|---|
| 2026-12-02 | start → in | $58,868 |

Family: [[Seasonality]] · Compare: [[Twin Trend]] · All agents: [[Agent leaderboard]] · Today: [[2026-12-08]]
