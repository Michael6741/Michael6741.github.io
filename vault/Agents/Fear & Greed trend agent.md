---
type: agent
family: "New data"
signal: "out"
paper_value: 10000.0
paper_return: 0.0000
last_365d_return: 0.1240
tests_passed: n/a
smart: "no"
db_trades: 0
db_win_rate: 0
updated: "2026-12-21 00:33 UTC"
tags: [agent, new-data, out]
---
# Fear & Greed trend agent

> Written by the bot once per daily close. Paper money only; this agent never trades for the real bot.

**Rule:** Holds [[Bitcoin|BTC]] above its 50-day average unless the Fear & Greed index (7-day average) is 80 or higher. Strategy note: [[Fear & Greed trend]]

## Right now (2026-12-20 close)
- Signal: **in cash** (all cash)
- Paper account: $10,000.00 from $10,000 (+0.0%) since 2026-12-03
- Same rules over the last 365 days, after costs: +12.4%, worst drop -19.2%, invested 47% of days

## What the research says
Notes about this agent: [[Team agents]] · [[Prediction market]]
Lessons for new data methods: [[Lesson - Combining agents did not beat Twin Trend]] · [[Lesson - Similar past days were a coin flip]]

## Votes that made money
Each vote is one stretch holding a position, from buying to selling, after costs.
- Last 365 days: **2 of 10** made money (20%), average win +17.5%, average loss -2.5%
- Since 2019: **23 of 82** made money (28%), average win +28.1%, average loss -3.9%
- Live paper: 0 of 0 closed votes made money

## Team details ([[Team agents]])
- [[Fear and Greed index]] now: 13 (data to 2026-12-20)

### Tested from 2019-01-01 vs [[Twin Trend]] ([[Walk-forward test]])
| | This agent | Twin Trend |
|---|---|---|
| Sharpe, normal costs | 1.08 | 1.41 |
| Sharpe, triple costs | 0.92 | 1.16 |
| Sharpe, a day late | 1.04 | 1.23 |
| Worst drop | -57.7% | -36.5% |

Did not beat Twin Trend, so the bot does not use it.


## Signal changes (memory)
| Close | Change | BTC price |
|---|---|---|
| 2026-12-02 | start → out | $58,868 |

Family: [[Team agents]] · Compare: [[Twin Trend]] · All agents: [[Agent leaderboard]] · Today: [[2026-12-20]]
