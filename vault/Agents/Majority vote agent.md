---
type: agent
family: "Team"
signal: "out"
paper_value: 10000.0
paper_return: 0.0000
last_365d_return: -0.0085
tests_passed: n/a
smart: "no"
db_trades: 0
db_win_rate: 0
updated: "2026-12-10 00:33 UTC"
tags: [agent, team, out]
---
# Majority vote agent

> Written by the bot once per daily close. Paper money only; this agent never trades for the real bot.

**Rule:** Holds [[Bitcoin|BTC]] and ETH (half each, sized to about 40% yearly volatility) only while at least 70% of the trend and volatility agents agree. One agent, one vote: no chasing last year's winners. Strategy note: [[Majority vote]]

## Right now (2026-12-09 close)
- Signal: **in cash** (all cash)
- Paper account: $10,000.00 from $10,000 (+0.0%) since 2026-12-04
- Same rules over the last 365 days, after costs: -0.9%, worst drop -9.5%, invested 34% of days

## What the research says
Notes about this agent: [[Beat the S&P 500 study (Dec 2026)]] · [[Team agents]] · [[Prediction market]]
Lessons for team methods: [[Lesson - Combining agents did not beat Twin Trend]] · [[Lesson - Simpler beat fancier]]

## Votes that made money
Each vote is one stretch holding a position, from buying to selling, after costs.
- Last 365 days: **4 of 17** made money (24%), average win +3.6%, average loss -1.1%
- Since 2019: **34 of 115** made money (30%), average win +6.8%, average loss -1.2%
- Live paper: 0 of 0 closed votes made money

## Team details ([[Team agents]])
- Trend agents agreeing: BTC 11%, ETH 0%

### Tested from 2019-01-01 vs [[Twin Trend]] ([[Walk-forward test]])
| | This agent | Twin Trend |
|---|---|---|
| Sharpe, normal costs | 1.11 | 1.41 |
| Sharpe, triple costs | 0.82 | 1.16 |
| Sharpe, a day late | 0.99 | 1.23 |
| Worst drop | -23.3% | -36.5% |

Did not beat Twin Trend, so the bot does not use it.


## Signal changes (memory)
| Close | Change | BTC price |
|---|---|---|
| 2026-12-02 | start → out | $58,868 |

Family: [[Team agents]] · Compare: [[Twin Trend]] · All agents: [[Agent leaderboard]] · Today: [[2026-12-09]]
