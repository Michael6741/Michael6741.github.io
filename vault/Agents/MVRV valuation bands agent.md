---
type: agent
family: "On-chain"
signal: "offline"
paper_value: 10000.0
paper_return: 0.0000
last_365d_return: 0.0000
tests_passed: 5
updated: "2026-12-03 15:59 UTC"
tags: [agent, on-chain, offline]
---
# MVRV valuation bands agent

> Written by the bot once per daily close. Paper money only; this agent never trades for the real bot.

> This agent needs on-chain data. The free Coin Metrics feed it was tested on stopped updating, so it sits in cash until a live source works. See [[On-chain data]] and [[Paid on-chain data for MVRV]].

**Rule:** Buys BTC when market value falls below its realized value (MVRV under 1), sells above 3.5. Strategy note: [[MVRV valuation bands]]

## Right now (2026-12-02 close)
- Signal: **offline (no live data)** (all cash)
- Paper account: $10,000.00 from $10,000 (+0.0%) since 2026-12-03
- Same rules over the last 365 days, after costs: +0.0%, worst drop +0.0%, invested 0% of days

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
| 2026-12-02 | start → offline | $58,868 |

Family: [[On-chain data]] · Compare: [[Twin Trend]] · All agents: [[Agent leaderboard]] · Today: [[2026-12-02]]
