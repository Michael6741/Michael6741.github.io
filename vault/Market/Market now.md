---
type: "market"
updated: "2026-12-04 06:51 UTC"
tags: [market]
---
# Market now

> Rebuilt by the bot every hour. Context only: [[Twin Trend]]'s rules make every trade, and this note can't change them.

- Crypto [[Fear and Greed index]]: **6 (Extreme Fear)**. 0 is extreme fear, 100 extreme greed.

## [[BTC]] on 2026-12-03: [[Bear market]], [[2025-26 bear market]]
| Measure | Now | Higher than this share of past days |
|---|---|---|
| [[50-day moving average\|distance from 50-day average]] | -26% | 3% |
| [[Volatility\|30-day volatility (yearly)]] | 59% | 48% |
| [[All-time high\|drop from all-time high]] | -58% | 37% |
| [[Momentum\|90-day change]] | -34% | 9% |

**The 15 most similar past days** (at least a month apart) were followed by:
- Next 30 days: median +6%, higher 67% of the time (all days: 57%), range -31% to +57%
- Next 90 days: median -11%, higher 33% of the time
- Price got back above its 50-day average within 30 days in 67% of them

Similar days: 2013-07-01, 2014-08-31, 2014-10-01, 2014-10-31, 2018-05-28, 2018-08-20, 2019-09-27, 2019-11-22, 2021-07-20, 2022-01-22, 2022-02-21, 2022-05-29, 2022-07-17, 2022-08-28, 2026-02-24

> [!warning] History, not a forecast
> Tested walk-forward from 2019, these readings didn't predict the next month: when they said "higher 50-75% of the time", the price was higher only about half the time (BTC: 51%). See [[Lesson - Similar past days were a coin flip]].

## [[ETH]] on 2026-12-03: [[Bear market]], [[2025-26 bear market]]
| Measure | Now | Higher than this share of past days |
|---|---|---|
| [[50-day moving average\|distance from 50-day average]] | -21% | 8% |
| [[Volatility\|30-day volatility (yearly)]] | 49% | 11% |
| [[All-time high\|drop from all-time high]] | -67% | 28% |
| [[Momentum\|90-day change]] | -34% | 13% |

**The 15 most similar past days** (at least a month apart) were followed by:
- Next 30 days: median +1%, higher 60% of the time (all days: 54%), range -46% to +33%
- Next 90 days: median +14%, higher 67% of the time
- Price got back above its 50-day average within 30 days in 73% of them

Similar days: 2016-10-29, 2016-11-29, 2018-08-06, 2018-11-03, 2019-09-06, 2019-10-24, 2019-12-16, 2022-10-19, 2023-06-15, 2023-09-01, 2023-10-12, 2024-09-16, 2025-03-01, 2025-04-05, 2026-06-30

> [!warning] History, not a forecast
> Tested walk-forward from 2019, these readings didn't predict the next month: when they said "higher 50-75% of the time", the price was higher only about half the time (BTC: 51%). See [[Lesson - Similar past days were a coin flip]].

## How to read this
- [[Similar past markets]] are matched on all four measures at once, by how unusual each is versus history. 15 cases is a small sample; treat a lopsided result as a lead, not a forecast.
- If the analogs keep disagreeing with the bot, write it up in the [[Ideas inbox]] so the next review can test it properly.

More history: [[Market data]] · [[Signal stats]] · Concepts: [[Market regime]] · [[Market sentiment]] · [[Lesson - Few independent cases]]

---
Built by `bot/market.py` from daily closes in `data/history/`. Context for reviews, not a trading rule. See [[How the bot learns]].
