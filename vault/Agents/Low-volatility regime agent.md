---
type: agent
family: "Volatility"
signal: "out"
paper_value: 9441.34
paper_return: -0.0559
last_365d_return: -0.3656
tests_passed: 1
smart: "no"
db_trades: 63288
db_win_rate: 0.389
updated: "2026-12-08 06:32 UTC"
tags: [agent, volatility, out]
---
# Low-volatility regime agent

> Written by the bot once per daily close. Paper money only; this agent never trades for the real bot.

**Rule:** Holds [[Bitcoin|BTC]] only when 30-day volatility is below 1.2x its 1-year median. Strategy note: [[Low-volatility regime]]

## Right now (2026-12-07 close)
- Signal: **in cash** (all cash)
- Paper account: $9,441.34 from $10,000 (-5.6%) since 2026-12-03
- Same rules over the last 365 days, after costs: -36.6%, worst drop -41.1%, invested 81% of days

## What the research says
Notes about this agent: [[Strategy shootout (Dec 2026)]] · [[Smarter agents]] · [[Trade database]] · [[Prediction market]]
Trade database: [[Findings - Low-volatility regime]]
Lessons for volatility methods: [[Lesson - Volatility sizing was the most useful add-on]] · [[Lesson - Calm markets were better to hold]]

## Smarter version ([[Smarter agents]])
Its self-tuning version didn't clear the bar, so it keeps its original settings.
- Original, 2019 on: +27.4%/yr, Sharpe 0.74, worst drop -74.5%
- Self-tuning, 2019 on: +24.0%/yr, Sharpe 0.87, worst drop -47.9%

## What the [[Trade database]] says
- 63,288 simulated trades across all its settings and coins; 39% made money, median trade -2.0%
- Won 51% of trades started in a [[Bull market]] vs 26% in a [[Bear market]]
- Calm markets 42% vs wild markets 39% ([[Volatility]])
- Far above the [[50-day moving average]] 37% vs far below 44%
- Best setting by average trade (100+ trades, gains capped at 200%): `{"mult": 1.5, "n": 60}` with no add-on, average +32.6%, 59% won, 217 trades

## Votes that made money
Each vote is one stretch holding a position, from buying to selling, after costs.
- Last 365 days: **2 of 4** made money (50%), average win +7.1%, average loss -18.7%
- Since 2019: **22 of 43** made money (51%), average win +28.8%, average loss -13.0%
- Live paper: 0 of 2 closed votes made money

## From the research ([[Strategy shootout (Dec 2026)]])
- Passed 1 of 6 tests · 2019-2026: +35.8%/yr, Sharpe 0.87, worst drop -74.6%

## Signal changes (memory)
| Close | Change | BTC price |
|---|---|---|
| 2026-12-03 | in → out | $52,753 |
| 2026-12-02 | out → in | $58,868 |
| 2026-12-03 | in → out | $52,753 |
| 2026-12-02 | start → in | $58,868 |

Family: [[Volatility]] · Compare: [[Twin Trend]] · All agents: [[Agent leaderboard]] · Today: [[2026-12-07]]
