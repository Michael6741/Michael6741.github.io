---
type: agent
family: "On-chain"
signal: "in"
paper_value: 8764.38
paper_return: -0.1236
last_365d_return: -0.5285
tests_passed: 1
smart: "no"
db_trades: 3398
db_win_rate: 0.529
updated: "2026-12-08 06:32 UTC"
tags: [agent, on-chain, in]
---
# Exchange net flows agent

> Written by the bot once per daily close. Paper money only; this agent never trades for the real bot.

**Rule:** Holds [[Bitcoin|BTC]] while more money left exchanges than arrived over 90 days. Strategy note: [[Exchange net flows]]

## Right now (2026-12-07 close)
- Signal: **invested** (BTC 100%)
- Paper account: $8,764.38 from $10,000 (-12.4%) since 2026-12-03
- Same rules over the last 365 days, after costs: -52.9%, worst drop -60.3%, invested 100% of days

## What the research says
Notes about this agent: [[Strategy shootout (Dec 2026)]] · [[Smarter agents]] · [[Trade database]] · [[Prediction market]]
Trade database: [[Findings - Exchange net flows]]
Lessons for on-chain methods: [[Lesson - Great backtests can be fake]] · [[Lesson - Few independent cases]]

## Smarter version ([[Smarter agents]])
Its self-tuning version didn't clear the bar, so it keeps its original settings.
- Original, 2019 on: +26.8%/yr, Sharpe 0.82, worst drop -64.7%
- Self-tuning, 2019 on: +19.1%/yr, Sharpe 0.79, worst drop -52.8%

## What the [[Trade database]] says
- 3,398 simulated trades across all its settings and coins; 53% made money, median trade +0.3%
- Won 57% of trades started in a [[Bull market]] vs 37% in a [[Bear market]]
- Calm markets 49% vs wild markets 58% ([[Volatility]])
- Far above the [[50-day moving average]] 65% vs far below 56%
- Best setting by average trade (100+ trades, gains capped at 200%): `{"n": 60}` with no add-on, average +4.7%, 58% won, 100 trades

## Votes that made money
Each vote is one stretch holding a position, from buying to selling, after costs.
- Last 365 days: no completed votes (holding since 2026-02-06, -33.0%)
- Since 2019: **0 of 1** made money (0%), average loss -42.5%
- Live paper: 0 of 0 closed votes made money (one open since 2026-12-02)

## From the research ([[Strategy shootout (Dec 2026)]])
- Passed 1 of 6 tests · 2019-2026: +26.8%/yr, Sharpe 0.82, worst drop -64.7%

## Signal changes (memory)
| Close | Change | BTC price |
|---|---|---|
| 2026-12-02 | start → in | $58,868 |

Family: [[On-chain data]] · Compare: [[Twin Trend]] · All agents: [[Agent leaderboard]] · Today: [[2026-12-07]]
