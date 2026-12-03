---
type: "market"
tags: [market]
---
# Bull and bear markets

A bear market here is a fall of at least 50% from a high; a bull market is a rise of at least 100% from a low. Stocks use 20% both ways, but crypto is about four times as jumpy, so smaller moves are just noise inside a bigger trend. Each phase runs from the high to the low (bear) or the low to the high (bull).

## BTC
| Phase | From | To | Days | Price | Move |
|---|---|---|---|---|---|
| Bull | 2010-07-18 | 2010-11-06 | 111 | $0.09 → $0.40 | +367% |
| Bear | 2010-11-06 | 2010-12-09 | 33 | $0.40 → $0.20 | -50% |
| Bull | 2010-12-09 | 2011-06-08 | 181 | $0.20 → $29.03 | +14416% |
| Bear | 2011-06-08 | 2011-11-18 | 163 | $29.03 → $2.11 | -93% |
| Bull | 2011-11-18 | 2013-04-09 | 508 | $2.11 → $231 | +10858% |
| Bear | 2013-04-09 | 2013-04-16 | 7 | $231 → $68.28 | -70% |
| Bull | 2013-04-16 | 2013-04-24 | 8 | $68.28 → $154 | +126% |
| Bear | 2013-04-24 | 2013-07-06 | 73 | $154 → $66.34 | -57% |
| Bull | 2013-07-06 | 2013-12-04 | 151 | $66.34 → $1,135 | +1611% |
| Bear | 2013-12-04 | 2015-01-14 | 406 | $1,135 → $176 | -85% |
| Bull | 2015-01-14 | 2017-12-16 | 1,067 | $176 → $19,641 | +11082% |
| Bear | 2017-12-16 | 2018-12-15 | 364 | $19,641 → $3,185 | -84% |
| Bull | 2018-12-15 | 2019-06-26 | 193 | $3,185 → $12,863 | +304% |
| Bear | 2019-06-26 | 2020-03-12 | 260 | $12,863 → $4,959 | -61% |
| Bull | 2020-03-12 | 2021-04-13 | 397 | $4,959 → $63,446 | +1179% |
| Bear | 2021-04-13 | 2021-07-20 | 98 | $63,446 → $29,767 | -53% |
| Bull | 2021-07-20 | 2021-11-08 | 111 | $29,767 → $67,542 | +127% |
| Bear | 2021-11-08 | 2022-11-09 | 366 | $67,542 → $15,758 | -77% |
| Bull | 2022-11-09 | 2025-10-06 | 1,062 | $15,758 → $124,824 | +692% |
| Bear (current) | 2025-10-06 | 2026-12-02 | 422 | $124,824 → $58,868 | -53% |

Completed bulls lasted 187 days at the median; bears 163 days.

## ETH
| Phase | From | To | Days | Price | Move |
|---|---|---|---|---|---|
| Bull | 2015-08-08 | 2015-08-13 | 5 | $1.20 → $1.88 | +57% |
| Bear | 2015-08-13 | 2015-10-21 | 69 | $1.88 → $0.42 | -78% |
| Bull | 2015-10-21 | 2016-06-16 | 239 | $0.42 → $20.73 | +4835% |
| Bear | 2016-06-16 | 2016-12-05 | 172 | $20.73 → $6.73 | -68% |
| Bull | 2016-12-05 | 2017-06-12 | 189 | $6.73 → $389 | +5680% |
| Bear | 2017-06-12 | 2017-07-16 | 34 | $389 → $155 | -60% |
| Bull | 2017-07-16 | 2018-01-13 | 181 | $155 → $1,380 | +790% |
| Bear | 2018-01-13 | 2018-04-06 | 83 | $1,380 → $370 | -73% |
| Bull | 2018-04-06 | 2018-05-05 | 29 | $370 → $811 | +119% |
| Bear | 2018-05-05 | 2018-12-15 | 224 | $811 → $82.83 | -90% |
| Bull | 2018-12-15 | 2019-06-26 | 193 | $82.83 → $334 | +303% |
| Bear | 2019-06-26 | 2019-12-17 | 174 | $334 → $122 | -64% |
| Bull | 2019-12-17 | 2020-02-14 | 59 | $122 → $285 | +134% |
| Bear | 2020-02-14 | 2020-03-12 | 27 | $285 → $110 | -61% |
| Bull | 2020-03-12 | 2021-05-11 | 425 | $110 → $4,156 | +3667% |
| Bear | 2021-05-11 | 2021-07-20 | 70 | $4,156 → $1,785 | -57% |
| Bull | 2021-07-20 | 2021-11-08 | 111 | $1,785 → $4,811 | +169% |
| Bear | 2021-11-08 | 2022-06-18 | 222 | $4,811 → $993 | -79% |
| Bull | 2022-06-18 | 2024-03-11 | 632 | $993 → $4,073 | +310% |
| Bear | 2024-03-11 | 2025-04-08 | 393 | $4,073 → $1,471 | -64% |
| Bull | 2025-04-08 | 2025-08-22 | 136 | $1,471 → $4,831 | +228% |
| Bear (current) | 2025-08-22 | 2026-12-02 | 467 | $4,831 → $1,645 | -66% |

Completed bulls lasted 181 days at the median; bears 128 days.

## What this means for the bot
- [[Twin Trend]] is built to sit out bears (price below the 50-day average) and ride bulls. Its biggest weakness is the first weeks of a new bull, when it waits for the trend to show, and sharp drops inside a bull, which cause whipsaws.
- Bears in crypto have lasted about a year and cut prices 70 to 90%. Holding through them is what the bot avoids.

---
Built by `bot/market.py` from daily closes in `data/history/`. Context for reviews, not a trading rule. See [[How the bot learns]].
