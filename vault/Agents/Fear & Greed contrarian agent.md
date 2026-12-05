---
type: agent
family: "New data"
signal: "in"
paper_value: 8316.25
paper_return: -0.1684
last_365d_return: -0.5072
tests_passed: n/a
smart: "no"
db_trades: 0
db_win_rate: 0
updated: "2026-12-05 05:33 UTC"
tags: [agent, new-data, in]
---
# Fear & Greed contrarian agent

> Written by the bot once per daily close. Paper money only; this agent never trades for the real bot.

**Rule:** Buys [[Bitcoin|BTC]] when the Fear & Greed index (7-day average) is below 25 and sells above 75. Strategy note: [[Fear & Greed contrarian]]

## Right now (2026-12-04 close)
- Signal: **invested** (BTC 100%)
- Paper account: $8,316.25 from $10,000 (-16.8%) since 2026-12-03
- Same rules over the last 365 days, after costs: -50.7%, worst drop -53.2%, invested 100% of days

## What the research says
Notes about this agent: [[Team agents]]
Lessons for new data methods: [[Lesson - Combining agents did not beat Twin Trend]] · [[Lesson - Similar past days were a coin flip]]

## Votes that made money
Each vote is one stretch holding a position, from buying to selling, after costs.
- Last 365 days: no completed votes (holding since 2025-03-02, -51.9%)
- Since 2019: **3 of 3** made money (100%), average win +16.1%
- Live paper: 0 of 0 closed votes made money (one open since 2026-12-02)

## Team details ([[Team agents]])
- [[Fear and Greed index]] now: 6 (data to 2026-12-04)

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

Family: [[Team agents]] · Compare: [[Twin Trend]] · All agents: [[Agent leaderboard]] · Today: [[2026-12-04]]
