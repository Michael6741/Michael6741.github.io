---
type: agent
family: "Team"
signal: "in"
paper_value: 10001.33
paper_return: 0.0001
last_365d_return: 0.0290
tests_passed: n/a
smart: "no"
db_trades: 0
db_win_rate: 0
updated: "2026-12-31 00:33 UTC"
tags: [agent, team, in]
---
# Conviction sizing agent

> Written by the bot once per daily close. Paper money only; this agent never trades for the real bot.

**Rule:** Holds [[Bitcoin|BTC]] and ETH in proportion to how many of the 7 trend agents agree, sized to about 40% yearly volatility. Strategy note: [[Conviction sizing]]

## Right now (2026-12-30 close)
- Signal: **invested** (BTC 21%, ETH 23%)
- Paper account: $10,001.33 from $10,000 (+0.0%) since 2026-12-03
- Same rules over the last 365 days, after costs: +2.9%, worst drop -13.0%, invested 82% of days

## What the research says
Notes about this agent: [[Team agents]] · [[Prediction market]]
Lessons for team methods: [[Lesson - Combining agents did not beat Twin Trend]] · [[Lesson - Simpler beat fancier]]

## Votes that made money
Each vote is one stretch holding a position, from buying to selling, after costs.
- Last 365 days: **4 of 21** made money (19%), average win +5.3%, average loss -1.4%
- Since 2019: **71 of 249** made money (29%), average win +6.4%, average loss -1.1%
- Live paper: 0 of 4 closed votes made money (one open since 2026-12-12)

## Team details ([[Team agents]])
- Trend agents agreeing: BTC 71%, ETH 71%

### Tested from 2019-01-01 vs [[Twin Trend]] ([[Walk-forward test]])
| | This agent | Twin Trend |
|---|---|---|
| Sharpe, normal costs | 1.18 | 1.41 |
| Sharpe, triple costs | 0.89 | 1.16 |
| Sharpe, a day late | 1.09 | 1.23 |
| Worst drop | -35.3% | -36.5% |

Did not beat Twin Trend, so the bot does not use it.


## Signal changes (memory)
| Close | Change | BTC price |
|---|---|---|
| 2026-12-09 | out → in | $50,439 |
| 2026-12-08 | in → out | $47,284 |
| 2026-12-09 | out → in | $50,439 |
| 2026-12-05 | in → out | $43,018 |
| 2026-12-02 | start → in | $58,868 |

Family: [[Team agents]] · Compare: [[Twin Trend]] · All agents: [[Agent leaderboard]] · Today: [[2026-12-30]]
