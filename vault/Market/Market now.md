---
type: "market"
updated: "2027-01-01 19:33 UTC"
tags: [market]
---
# Market now

> Rebuilt by the bot every hour. Context only: [[Twin Trend]]'s rules make every trade, and this note can't change them.

- Crypto [[Fear and Greed index]]: **19 (Extreme Fear)**. 0 is extreme fear, 100 extreme greed.

## [[BTC]] on 2026-12-31: [[Bear market]], [[2025-26 bear market]]
| Measure | Now | Higher than this share of past days |
|---|---|---|
| [[50-day moving average\|distance from 50-day average]] | -8% | 22% |
| [[Volatility\|30-day volatility (yearly)]] | 67% | 58% |
| [[All-time high\|drop from all-time high]] | -60% | 31% |
| [[Momentum\|90-day change]] | -42% | 6% |

**The 15 most similar past days** (at least a month apart) were followed by:
- Next 30 days: median +2%, higher 60% of the time (all days: 56%), range -28% to +46%
- Next 90 days: median -10%, higher 40% of the time
- Price got back above its 50-day average within 30 days in 67% of them

Similar days: 2013-07-27, 2014-05-13, 2014-08-31, 2014-10-15, 2018-03-28, 2018-05-24, 2018-08-08, 2019-10-09, 2019-11-18, 2019-12-18, 2021-07-17, 2022-06-10, 2022-07-16, 2022-08-19, 2022-11-08

> [!warning] History, not a forecast
> Tested walk-forward from 2019, these readings didn't predict the next month: when they said "higher 50-75% of the time", the price was higher only about half the time (BTC: 51%). See [[Lesson - Similar past days were a coin flip]].

## [[ETH]] on 2026-12-31: [[Bear market]], [[2025-26 bear market]]
| Measure | Now | Higher than this share of past days |
|---|---|---|
| [[50-day moving average\|distance from 50-day average]] | +0% | 47% |
| [[Volatility\|30-day volatility (yearly)]] | 61% | 26% |
| [[All-time high\|drop from all-time high]] | -67% | 27% |
| [[Momentum\|90-day change]] | -40% | 9% |

**The 15 most similar past days** (at least a month apart) were followed by:
- Next 30 days: median +7%, higher 67% of the time (all days: 53%), range -58% to +58%
- Next 90 days: median +17%, higher 73% of the time
- Price got back above its 50-day average within 30 days in 93% of them

Similar days: 2017-01-02, 2018-07-30, 2018-11-07, 2019-09-23, 2019-11-03, 2020-01-08, 2022-10-25, 2022-12-13, 2023-10-11, 2024-09-19, 2024-10-25, 2025-05-06, 2026-04-03, 2026-07-06, 2026-08-10

> [!warning] History, not a forecast
> Tested walk-forward from 2019, these readings didn't predict the next month: when they said "higher 50-75% of the time", the price was higher only about half the time (BTC: 51%). See [[Lesson - Similar past days were a coin flip]].

## How to read this
- [[Similar past markets]] are matched on all four measures at once, by how unusual each is versus history. 15 cases is a small sample; treat a lopsided result as a lead, not a forecast.
- If the analogs keep disagreeing with the bot, write it up in the [[Ideas inbox]] so the next review can test it properly.

More history: [[Market data]] · [[Signal stats]] · Concepts: [[Market regime]] · [[Market sentiment]] · [[Lesson - Few independent cases]]

---
Built by `bot/market.py` from daily closes in `data/history/`. Context for reviews, not a trading rule. See [[How the bot learns]].
