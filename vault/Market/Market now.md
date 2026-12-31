---
type: "market"
updated: "2026-12-31 11:06 UTC"
tags: [market]
---
# Market now

> Rebuilt by the bot every hour. Context only: [[Twin Trend]]'s rules make every trade, and this note can't change them.

- Crypto [[Fear and Greed index]]: **19 (Extreme Fear)**. 0 is extreme fear, 100 extreme greed.

## [[BTC]] on 2026-12-30: [[Bear market]], [[2025-26 bear market]]
| Measure | Now | Higher than this share of past days |
|---|---|---|
| [[50-day moving average\|distance from 50-day average]] | -8% | 22% |
| [[Volatility\|30-day volatility (yearly)]] | 68% | 60% |
| [[All-time high\|drop from all-time high]] | -60% | 32% |
| [[Momentum\|90-day change]] | -41% | 6% |

**The 15 most similar past days** (at least a month apart) were followed by:
- Next 30 days: median +1%, higher 53% of the time (all days: 56%), range -31% to +46%
- Next 90 days: median -15%, higher 40% of the time
- Price got back above its 50-day average within 30 days in 67% of them

Similar days: 2013-07-27, 2014-03-26, 2014-05-13, 2014-10-15, 2014-11-22, 2018-03-25, 2018-05-24, 2018-08-08, 2019-09-24, 2019-11-18, 2019-12-18, 2021-07-17, 2022-06-07, 2022-07-18, 2022-08-19

> [!warning] History, not a forecast
> Tested walk-forward from 2019, these readings didn't predict the next month: when they said "higher 50-75% of the time", the price was higher only about half the time (BTC: 51%). See [[Lesson - Similar past days were a coin flip]].

## [[ETH]] on 2026-12-30: [[Bear market]], [[2025-26 bear market]]
| Measure | Now | Higher than this share of past days |
|---|---|---|
| [[50-day moving average\|distance from 50-day average]] | -1% | 45% |
| [[Volatility\|30-day volatility (yearly)]] | 63% | 29% |
| [[All-time high\|drop from all-time high]] | -67% | 27% |
| [[Momentum\|90-day change]] | -41% | 8% |

**The 15 most similar past days** (at least a month apart) were followed by:
- Next 30 days: median +7%, higher 67% of the time (all days: 53%), range -48% to +58%
- Next 90 days: median +27%, higher 73% of the time
- Price got back above its 50-day average within 30 days in 93% of them

Similar days: 2017-01-02, 2018-07-30, 2018-11-04, 2019-09-23, 2019-11-03, 2020-01-08, 2022-10-25, 2022-12-13, 2023-10-11, 2024-09-19, 2024-10-25, 2025-04-05, 2025-05-06, 2026-04-03, 2026-07-06

> [!warning] History, not a forecast
> Tested walk-forward from 2019, these readings didn't predict the next month: when they said "higher 50-75% of the time", the price was higher only about half the time (BTC: 51%). See [[Lesson - Similar past days were a coin flip]].

## How to read this
- [[Similar past markets]] are matched on all four measures at once, by how unusual each is versus history. 15 cases is a small sample; treat a lopsided result as a lead, not a forecast.
- If the analogs keep disagreeing with the bot, write it up in the [[Ideas inbox]] so the next review can test it properly.

More history: [[Market data]] · [[Signal stats]] · Concepts: [[Market regime]] · [[Market sentiment]] · [[Lesson - Few independent cases]]

---
Built by `bot/market.py` from daily closes in `data/history/`. Context for reviews, not a trading rule. See [[How the bot learns]].
