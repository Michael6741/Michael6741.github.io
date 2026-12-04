---
type: agent
family: "Team"
signal: "in"
paper_value: 9987.36
paper_return: -0.0013
last_365d_return: 0.0181
tests_passed: n/a
smart: "no"
db_trades: 0
db_win_rate: 0
updated: "2026-12-04 00:38 UTC"
tags: [agent, team, in]
---
# Conviction sizing agent

> Written by the bot once per daily close. Paper money only; this agent never trades for the real bot.

**Rule:** Holds [[Bitcoin|BTC]] and ETH in proportion to how many of the 7 trend agents agree, sized to about 40% yearly volatility. Strategy note: [[Conviction sizing]]

## Right now (2026-12-02 close)
- Signal: **invested** (BTC 7%, ETH 6%)
- Paper account: $9,987.36 from $10,000 (-0.1%) since 2026-12-03
- Same rules over the last 365 days, after costs: +1.8%, worst drop -13.8%, invested 82% of days

## What the research says
Notes about this agent: [[Team agents]]
Lessons for team methods: [[Lesson - Combining agents did not beat Twin Trend]] · [[Lesson - Simpler beat fancier]]

## Votes that made money
Each vote is one stretch holding a position, from buying to selling, after costs.
- Last 365 days: **4 of 22** made money (18%), average win +5.6%, average loss -1.2%
- Since 2019: **71 of 245** made money (29%), average win +6.7%, average loss -1.2%
- Live paper: 0 of 0 closed votes made money (one open since 2026-12-02)

## Team details ([[Team agents]])
- Trend agents agreeing: BTC 14%, ETH 14%

### Tested from 2019-01-01 vs [[Twin Trend]] ([[Walk-forward test]])
| | This agent | Twin Trend |
|---|---|---|
| Sharpe, normal costs | 1.19 | 1.41 |
| Sharpe, triple costs | 0.89 | 1.16 |
| Sharpe, a day late | 1.09 | 1.23 |
| Worst drop | -35.3% | -36.5% |

Did not beat Twin Trend, so the bot does not use it.


## Signal changes (memory)
| Close | Change | BTC price |
|---|---|---|
| 2026-12-02 | start → in | $58,868 |

Family: [[Team agents]] · Compare: [[Twin Trend]] · All agents: [[Agent leaderboard]] · Today: [[2026-12-02]]
