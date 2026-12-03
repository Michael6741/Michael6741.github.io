---
type: agent
family: "On-chain"
signal: "offline"
paper_value: 9974.52
paper_return: -0.0025
last_365d_return: 0.0000
tests_passed: 1
smart: "no"
db_trades: 1790
db_win_rate: 0.47
updated: "2026-12-03 16:25 UTC"
tags: [agent, on-chain, offline]
---
# Active-address momentum agent

> Written by the bot once per daily close. Paper money only; this agent never trades for the real bot.

> This agent needs on-chain data. The free Coin Metrics feed it was tested on stopped updating, so it sits in cash until a live source works. See [[On-chain data]] and [[Paid on-chain data for MVRV]].

**Rule:** Holds BTC while 30-day active addresses are above their 90-day average. Strategy note: [[Active-address momentum]]

## Right now (2026-12-02 close)
- Signal: **offline (no live data)** (all cash)
- Paper account: $9,974.52 from $10,000 (-0.3%) since 2026-12-03
- Same rules over the last 365 days, after costs: +0.0%, worst drop +0.0%, invested 0% of days

## Smarter version ([[Smarter agents]])
Its self-tuning version didn't clear the bar, so it keeps its original settings.
- Original, 2019 on: +37.0%/yr, Sharpe 0.90, worst drop -66.3%
- Self-tuning, 2019 on: +19.7%/yr, Sharpe 0.84, worst drop -33.6%

## What the [[Trade database]] says
- 1,790 simulated trades across all its settings and coins; 47% made money, median trade -0.4%
- Won 57% of trades started in a [[Bull market]] vs 21% in a [[Bear market]]
- Calm markets 49% vs wild markets 49% ([[Volatility]])
- Far above the [[50-day moving average]] 53% vs far below 44%
- Best setting by average trade (100+ trades, gains capped at 200%): `{"fast": 14, "slow": 60}` with no add-on, average +13.7%, 50% won, 119 trades

## Votes that made money
Each vote is one stretch holding a position, from buying to selling, after costs.
- Last 365 days: no completed votes
- Since 2019: no completed votes
- Live paper: 0 of 1 closed votes made money

## From the research ([[Strategy shootout (Dec 2026)]])
- Passed 1 of 6 tests · 2019-2026: +37.0%/yr, Sharpe 0.90, worst drop -66.3%

## Signal changes (memory)
| Close | Change | BTC price |
|---|---|---|
| 2026-12-02 | in → offline | $58,868 |
| 2026-12-02 | start → in | $58,868 |

Family: [[On-chain data]] · Compare: [[Twin Trend]] · All agents: [[Agent leaderboard]] · Today: [[2026-12-02]]
