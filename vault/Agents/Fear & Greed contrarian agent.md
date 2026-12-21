---
type: agent
family: "New data"
signal: "in"
paper_value: 8572.16
paper_return: -0.1428
last_365d_return: -0.4744
tests_passed: n/a
smart: "no"
db_trades: 0
db_win_rate: 0
updated: "2026-12-21 00:33 UTC"
tags: [agent, new-data, in]
---
# Fear & Greed contrarian agent

> Written by the bot once per daily close. Paper money only; this agent never trades for the real bot.

**Rule:** Buys [[Bitcoin|BTC]] when the Fear & Greed index (7-day average) is below 25 and sells above 75. Strategy note: [[Fear & Greed contrarian]]

## Right now (2026-12-20 close)
- Signal: **invested** (BTC 100%)
- Paper account: $8,572.16 from $10,000 (-14.3%) since 2026-12-03
- Same rules over the last 365 days, after costs: -47.4%, worst drop -55.7%, invested 100% of days

## What the research says
Notes about this agent: [[Team agents]] · [[Prediction market]]
Lessons for new data methods: [[Lesson - Combining agents did not beat Twin Trend]] · [[Lesson - Similar past days were a coin flip]]

## Votes that made money
Each vote is one stretch holding a position, from buying to selling, after costs.
- Last 365 days: no completed votes (holding since 2025-03-02, -50.9%)
- Since 2019: **3 of 3** made money (100%), average win +16.1%
- Live paper: 0 of 0 closed votes made money (one open since 2026-12-02)

## Team details ([[Team agents]])
- [[Fear and Greed index]] now: 13 (data to 2026-12-20)

### Tested from 2019-01-01 vs [[Twin Trend]] ([[Walk-forward test]])
| | This agent | Twin Trend |
|---|---|---|
| Sharpe, normal costs | 0.40 | 1.41 |
| Sharpe, triple costs | 0.40 | 1.16 |
| Sharpe, a day late | 0.44 | 1.23 |
| Worst drop | -69.0% | -36.5% |

Did not beat Twin Trend, so the bot does not use it.


## Signal changes (memory)
| Close | Change | BTC price |
|---|---|---|
| 2026-12-02 | start → in | $58,868 |

Family: [[Team agents]] · Compare: [[Twin Trend]] · All agents: [[Agent leaderboard]] · Today: [[2026-12-20]]
