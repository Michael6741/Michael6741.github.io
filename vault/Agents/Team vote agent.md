---
type: agent
family: "Team"
signal: "out"
paper_value: 9740.11
paper_return: -0.0260
last_365d_return: -0.1161
tests_passed: n/a
smart: "no"
db_trades: 0
db_win_rate: 0
updated: "2026-12-10 00:33 UTC"
tags: [agent, team, out]
---
# Team vote agent

> Written by the bot once per daily close. Paper money only; this agent never trades for the real bot.

**Rule:** Each month, follows the 8 agents with the best Sharpe over the past year, weighted by that Sharpe. Strategy note: [[Team vote]]

## Right now (2026-12-09 close)
- Signal: **in cash** (all cash)
- Paper account: $9,740.11 from $10,000 (-2.6%) since 2026-12-03
- Same rules over the last 365 days, after costs: -11.6%, worst drop -13.8%, invested 75% of days

## What the research says
Notes about this agent: [[Beat the S&P 500 study (Dec 2026)]] · [[Lesson - Picking last year's best agents backfired]] · [[Team agents]] · [[Prediction market]]
Lessons for team methods: [[Lesson - Combining agents did not beat Twin Trend]] · [[Lesson - Simpler beat fancier]]

## Votes that made money
Each vote is one stretch holding a position, from buying to selling, after costs.
- Last 365 days: **2 of 5** made money (40%), average win +1.2%, average loss -3.6%
- Since 2019: **75 of 144** made money (52%), average win +6.5%, average loss -3.0%
- Live paper: 0 of 1 closed votes made money

## Team details ([[Team agents]])
- Following now: [[Time-series momentum agent|Time-series momentum]] (32%), [[Moving-average filter agent|Moving-average filter]] (27%), [[MACD agent|MACD]] (15%), [[Buy after deep crashes agent|Buy after deep crashes]] (11%), [[Moving-average crossover agent|Moving-average crossover]] (11%), [[Multi-length trend vote agent|Multi-length trend vote]] (4%)

### Tested from 2019-01-01 vs [[Twin Trend]] ([[Walk-forward test]])
| | This agent | Twin Trend |
|---|---|---|
| Sharpe, normal costs | 0.95 | 1.41 |
| Sharpe, triple costs | 0.75 | 1.16 |
| Sharpe, a day late | 0.87 | 1.23 |
| Worst drop | -45.4% | -36.5% |

Did not beat Twin Trend, so the bot does not use it.


## Signal changes (memory)
| Close | Change | [[Bitcoin\|BTC]] price |
|---|---|---|
| 2026-12-04 | in → out | $45,443 |
| 2026-12-02 | start → in | $58,868 |

Family: [[Team agents]] · Compare: [[Twin Trend]] · All agents: [[Agent leaderboard]] · Today: [[2026-12-09]]
