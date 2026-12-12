---
type: agent
family: "On-chain"
signal: "out"
paper_value: 10000.0
paper_return: 0.0000
last_365d_return: -0.2634
tests_passed: 0
smart: "no"
db_trades: 1506
db_win_rate: 0.463
updated: "2026-12-12 00:33 UTC"
tags: [agent, on-chain, out]
---
# Hash-rate ribbon agent

> Written by the bot once per daily close. Paper money only; this agent never trades for the real bot.

**Rule:** Holds [[Bitcoin|BTC]] while 14-day hash rate is above its 60-day average. Strategy note: [[Hash-rate ribbon]]

## Right now (2026-12-11 close)
- Signal: **in cash** (all cash)
- Paper account: $10,000.00 from $10,000 (+0.0%) since 2026-12-03
- Same rules over the last 365 days, after costs: -26.3%, worst drop -33.9%, invested 39% of days

## What the research says
Notes about this agent: [[Strategy shootout (Dec 2026)]] · [[Smarter agents]] · [[Trade database]] · [[Prediction market]]
Trade database: [[Findings - Hash-rate ribbon]]
Lessons for on-chain methods: [[Lesson - Great backtests can be fake]] · [[Lesson - Few independent cases]]

## Smarter version ([[Smarter agents]])
Its self-tuning version didn't clear the bar, so it keeps its original settings.
- Original, 2019 on: +44.1%/yr, Sharpe 0.94, worst drop -79.4%
- Self-tuning, 2019 on: +17.3%/yr, Sharpe 0.59, worst drop -77.4%

## What the [[Trade database]] says
- 1,506 simulated trades across all its settings and coins; 46% made money, median trade -0.4%
- Won 54% of trades started in a [[Bull market]] vs 26% in a [[Bear market]]
- Calm markets 51% vs wild markets 54% ([[Volatility]])
- Far above the [[50-day moving average]] 54% vs far below 46%
- Best setting by average trade (100+ trades, gains capped at 200%): `{"fast": 7, "slow": 30}` with only above the 200-day average, average +7.2%, 45% won, 172 trades

## Votes that made money
Each vote is one stretch holding a position, from buying to selling, after costs.
- Last 365 days: **5 of 11** made money (45%), average win +2.9%, average loss -6.9%
- Since 2019: **6 of 13** made money (46%), average win +2.9%, average loss -8.3%
- Live paper: 0 of 0 closed votes made money

## From the research ([[Strategy shootout (Dec 2026)]])
- Passed 0 of 6 tests · 2019-2026: +44.1%/yr, Sharpe 0.94, worst drop -79.4%

## Signal changes (memory)
| Close | Change | BTC price |
|---|---|---|
| 2026-12-02 | start → out | $58,868 |

Family: [[On-chain data]] · Compare: [[Twin Trend]] · All agents: [[Agent leaderboard]] · Today: [[2026-12-11]]
