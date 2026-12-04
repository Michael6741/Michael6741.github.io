---
type: agent
family: "On-chain"
signal: "out"
paper_value: 10000.0
paper_return: 0.0000
last_365d_return: 0.0000
tests_passed: 5
smart: "no"
db_trades: 1460
db_win_rate: 0.346
updated: "2026-12-04 06:51 UTC"
tags: [agent, on-chain, out]
---
# MVRV valuation bands agent

> Written by the bot once per daily close. Paper money only; this agent never trades for the real bot.

**Rule:** Buys [[Bitcoin|BTC]] when market value falls below its realized value (MVRV under 1), sells above 3.5. Strategy note: [[MVRV valuation bands]]

## Right now (2026-12-03 close)
- Signal: **in cash** (all cash)
- Paper account: $10,000.00 from $10,000 (+0.0%) since 2026-12-03
- Same rules over the last 365 days, after costs: +0.0%, worst drop +0.0%, invested 0% of days

## What the research says
Notes about this agent: [[Strategy shootout (Dec 2026)]] · [[Paid on-chain data for MVRV]] · [[Smarter agents]] · [[Trade database]]
Trade database: [[Findings - MVRV valuation bands]]
Lessons for on-chain methods: [[Lesson - Great backtests can be fake]] · [[Lesson - Few independent cases]]

## Smarter version ([[Smarter agents]])
Its self-tuning version didn't clear the bar, so it keeps its original settings.
- Original, 2019 on: +61.1%/yr, Sharpe 1.18, worst drop -61.4%
- Self-tuning, 2019 on: +17.5%/yr, Sharpe 0.62, worst drop -74.3%

## What the [[Trade database]] says
- 1,460 simulated trades across all its settings and coins; 35% made money, median trade -1.9%
- Won 36% of trades started in a [[Bull market]] vs 31% in a [[Bear market]]
- Calm markets 35% vs wild markets 43% ([[Volatility]])
- Far above the [[50-day moving average]] 27% vs far below 60%

## Votes that made money
Each vote is one stretch holding a position, from buying to selling, after costs.
- Last 365 days: no completed votes
- Since 2019: no completed votes
- Live paper: 0 of 0 closed votes made money

## From the research ([[Strategy shootout (Dec 2026)]])
- Passed 5 of 6 tests · 2019-2026: +61.1%/yr, Sharpe 1.18, worst drop -61.5%

## Signal changes (memory)
| Close | Change | BTC price |
|---|---|---|
| 2026-12-02 | start → out | $58,868 |

Family: [[On-chain data]] · Compare: [[Twin Trend]] · All agents: [[Agent leaderboard]] · Today: [[2026-12-03]]
