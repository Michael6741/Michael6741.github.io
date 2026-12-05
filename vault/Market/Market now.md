---
type: "market"
updated: "2026-12-05 15:33 UTC"
tags: [market]
---
# Market now

> Rebuilt by the bot every hour. Context only: [[Twin Trend]]'s rules make every trade, and this note can't change them.

- Crypto [[Fear and Greed index]]: **9 (Extreme Fear)**. 0 is extreme fear, 100 extreme greed.

## [[BTC]] on 2026-12-04: [[Bear market]], [[2025-26 bear market]]
| Measure | Now | Higher than this share of past days |
|---|---|---|
| [[50-day moving average\|distance from 50-day average]] | -36% | 1% |
| [[Volatility\|30-day volatility (yearly)]] | 83% | 72% |
| [[All-time high\|drop from all-time high]] | -64% | 26% |
| [[Momentum\|90-day change]] | -43% | 5% |

**The 15 most similar past days** (at least a month apart) were followed by:
- Next 30 days: median +2%, higher 60% of the time (all days: 57%), range -40% to +33%
- Next 90 days: median -7%, higher 40% of the time
- Price got back above its 50-day average within 30 days in 40% of them

Similar days: 2011-09-04, 2013-07-04, 2014-02-25, 2014-04-09, 2014-10-08, 2015-01-11, 2018-04-01, 2018-06-22, 2018-08-10, 2018-11-23, 2019-09-26, 2022-05-11, 2022-06-15, 2022-07-15, 2022-11-09

> [!warning] History, not a forecast
> Tested walk-forward from 2019, these readings didn't predict the next month: when they said "higher 50-75% of the time", the price was higher only about half the time (BTC: 51%). See [[Lesson - Similar past days were a coin flip]].

## [[ETH]] on 2026-12-04: [[Bear market]], [[2025-26 bear market]]
| Measure | Now | Higher than this share of past days |
|---|---|---|
| [[50-day moving average\|distance from 50-day average]] | -30% | 3% |
| [[Volatility\|30-day volatility (yearly)]] | 72% | 41% |
| [[All-time high\|drop from all-time high]] | -71% | 24% |
| [[Momentum\|90-day change]] | -43% | 7% |

**The 15 most similar past days** (at least a month apart) were followed by:
- Next 30 days: median +10%, higher 60% of the time (all days: 54%), range -46% to +46%
- Next 90 days: median +14%, higher 60% of the time
- Price got back above its 50-day average within 30 days in 67% of them

Similar days: 2016-12-04, 2018-03-28, 2018-08-12, 2018-11-17, 2019-02-07, 2019-08-29, 2019-12-21, 2022-05-09, 2022-06-10, 2022-12-16, 2024-09-06, 2025-02-28, 2025-03-30, 2026-02-24, 2026-06-10

> [!warning] History, not a forecast
> Tested walk-forward from 2019, these readings didn't predict the next month: when they said "higher 50-75% of the time", the price was higher only about half the time (BTC: 51%). See [[Lesson - Similar past days were a coin flip]].

## How to read this
- [[Similar past markets]] are matched on all four measures at once, by how unusual each is versus history. 15 cases is a small sample; treat a lopsided result as a lead, not a forecast.
- If the analogs keep disagreeing with the bot, write it up in the [[Ideas inbox]] so the next review can test it properly.

More history: [[Market data]] · [[Signal stats]] · Concepts: [[Market regime]] · [[Market sentiment]] · [[Lesson - Few independent cases]]

---
Built by `bot/market.py` from daily closes in `data/history/`. Context for reviews, not a trading rule. See [[How the bot learns]].
