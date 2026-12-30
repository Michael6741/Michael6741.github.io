---
type: "market"
updated: "2026-12-30 07:33 UTC"
tags: [market]
---
# Market now

> Rebuilt by the bot every hour. Context only: [[Twin Trend]]'s rules make every trade, and this note can't change them.

- Crypto [[Fear and Greed index]]: **10 (Extreme Fear)**. 0 is extreme fear, 100 extreme greed.

## [[BTC]] on 2026-12-29: [[Bear market]], [[2025-26 bear market]]
| Measure | Now | Higher than this share of past days |
|---|---|---|
| [[50-day moving average\|distance from 50-day average]] | -12% | 14% |
| [[Volatility\|30-day volatility (yearly)]] | 68% | 59% |
| [[All-time high\|drop from all-time high]] | -62% | 30% |
| [[Momentum\|90-day change]] | -43% | 5% |

**The 15 most similar past days** (at least a month apart) were followed by:
- Next 30 days: median +2%, higher 60% of the time (all days: 56%), range -28% to +57%
- Next 90 days: median -11%, higher 33% of the time
- Price got back above its 50-day average within 30 days in 67% of them

Similar days: 2013-07-02, 2014-04-09, 2014-05-11, 2014-08-31, 2014-10-16, 2018-03-28, 2018-05-29, 2018-08-08, 2019-09-26, 2019-12-19, 2021-07-20, 2022-05-13, 2022-06-12, 2022-07-16, 2022-08-26

> [!warning] History, not a forecast
> Tested walk-forward from 2019, these readings didn't predict the next month: when they said "higher 50-75% of the time", the price was higher only about half the time (BTC: 51%). See [[Lesson - Similar past days were a coin flip]].

## [[ETH]] on 2026-12-29: [[Bear market]], [[2025-26 bear market]]
| Measure | Now | Higher than this share of past days |
|---|---|---|
| [[50-day moving average\|distance from 50-day average]] | -5% | 35% |
| [[Volatility\|30-day volatility (yearly)]] | 63% | 28% |
| [[All-time high\|drop from all-time high]] | -68% | 25% |
| [[Momentum\|90-day change]] | -43% | 7% |

**The 15 most similar past days** (at least a month apart) were followed by:
- Next 30 days: median +6%, higher 60% of the time (all days: 53%), range -46% to +39%
- Next 90 days: median +18%, higher 64% of the time
- Price got back above its 50-day average within 30 days in 87% of them

Similar days: 2016-12-28, 2018-08-03, 2018-10-28, 2019-09-14, 2019-10-22, 2020-01-05, 2022-10-16, 2022-12-11, 2023-10-11, 2024-09-17, 2025-04-05, 2025-05-06, 2026-03-29, 2026-06-15, 2026-11-25

> [!warning] History, not a forecast
> Tested walk-forward from 2019, these readings didn't predict the next month: when they said "higher 50-75% of the time", the price was higher only about half the time (BTC: 51%). See [[Lesson - Similar past days were a coin flip]].

## How to read this
- [[Similar past markets]] are matched on all four measures at once, by how unusual each is versus history. 15 cases is a small sample; treat a lopsided result as a lead, not a forecast.
- If the analogs keep disagreeing with the bot, write it up in the [[Ideas inbox]] so the next review can test it properly.

More history: [[Market data]] · [[Signal stats]] · Concepts: [[Market regime]] · [[Market sentiment]] · [[Lesson - Few independent cases]]

---
Built by `bot/market.py` from daily closes in `data/history/`. Context for reviews, not a trading rule. See [[How the bot learns]].
