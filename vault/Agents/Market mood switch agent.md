---
type: agent
family: "Team"
signal: "out"
paper_value: 10000.0
paper_return: 0.0000
last_365d_return: -0.0633
tests_passed: n/a
smart: "no"
db_trades: 0
db_win_rate: 0
updated: "2026-12-04 00:38 UTC"
tags: [agent, team, out]
---
# Market mood switch agent

> Written by the bot once per daily close. Paper money only; this agent never trades for the real bot.

**Rule:** Each January, learns which 3 agents did best in bull, bear and sideways markets; each day follows the ones that suit today's mood. Strategy note: [[Market mood switch]]

## Right now (2026-12-02 close)
- Signal: **in cash** (all cash)
- Paper account: $10,000.00 from $10,000 (+0.0%) since 2026-12-03
- Same rules over the last 365 days, after costs: -6.3%, worst drop -11.8%, invested 58% of days

## What the research says
Notes about this agent: [[Team agents]]
Lessons for team methods: [[Lesson - Combining agents did not beat Twin Trend]] · [[Lesson - Simpler beat fancier]]

## Votes that made money
Each vote is one stretch holding a position, from buying to selling, after costs.
- Last 365 days: **3 of 12** made money (25%), average win +4.2%, average loss -1.8%
- Since 2019: **32 of 122** made money (26%), average win +15.3%, average loss -2.1%
- Live paper: 0 of 0 closed votes made money

## Team details ([[Team agents]])
- Market mood today: **bear** ([[Market regime|market mood]])
- Following now: [[Halving cycle agent|Halving cycle]], [[Moving-average crossover agent|Moving-average crossover]], [[Donchian breakout agent|Donchian breakout]]

### Tested from 2019-01-01 vs [[Twin Trend]] ([[Walk-forward test]])
| | This agent | Twin Trend |
|---|---|---|
| Sharpe, normal costs | 1.03 | 1.41 |
| Sharpe, triple costs | 0.81 | 1.16 |
| Sharpe, a day late | 0.94 | 1.23 |
| Worst drop | -49.0% | -36.5% |

Did not beat Twin Trend, so the bot does not use it.


## Signal changes (memory)
| Close | Change | [[Bitcoin\|BTC]] price |
|---|---|---|
| 2026-12-02 | start → out | $58,868 |

Family: [[Team agents]] · Compare: [[Twin Trend]] · All agents: [[Agent leaderboard]] · Today: [[2026-12-02]]
