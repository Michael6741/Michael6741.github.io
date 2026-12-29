---
type: "market"
updated: "2026-12-29 11:33 UTC"
tags: [market]
---
# Market now

> Rebuilt by the bot every hour. Context only: [[Twin Trend]]'s rules make every trade, and this note can't change them.

- Crypto [[Fear and Greed index]]: **12 (Extreme Fear)**. 0 is extreme fear, 100 extreme greed.

## [[BTC]] on 2026-12-28: [[Bear market]], [[2025-26 bear market]]
| Measure | Now | Higher than this share of past days |
|---|---|---|
| [[50-day moving average\|distance from 50-day average]] | -11% | 16% |
| [[Volatility\|30-day volatility (yearly)]] | 69% | 61% |
| [[All-time high\|drop from all-time high]] | -61% | 31% |
| [[Momentum\|90-day change]] | -41% | 6% |

**The 15 most similar past days** (at least a month apart) were followed by:
- Next 30 days: median +8%, higher 67% of the time (all days: 56%), range -28% to +50%
- Next 90 days: median -15%, higher 40% of the time
- Price got back above its 50-day average within 30 days in 67% of them

Similar days: 2013-07-02, 2014-04-09, 2014-05-11, 2014-10-13, 2018-03-28, 2018-05-24, 2018-06-23, 2018-08-08, 2019-09-24, 2019-12-18, 2021-07-16, 2022-05-13, 2022-06-12, 2022-07-16, 2022-08-19

> [!warning] History, not a forecast
> Tested walk-forward from 2019, these readings didn't predict the next month: when they said "higher 50-75% of the time", the price was higher only about half the time (BTC: 51%). See [[Lesson - Similar past days were a coin flip]].

## [[ETH]] on 2026-12-28: [[Bear market]], [[2025-26 bear market]]
| Measure | Now | Higher than this share of past days |
|---|---|---|
| [[50-day moving average\|distance from 50-day average]] | -3% | 39% |
| [[Volatility\|30-day volatility (yearly)]] | 64% | 29% |
| [[All-time high\|drop from all-time high]] | -67% | 26% |
| [[Momentum\|90-day change]] | -41% | 8% |

**The 15 most similar past days** (at least a month apart) were followed by:
- Next 30 days: median +7%, higher 73% of the time (all days: 53%), range -48% to +58%
- Next 90 days: median +19%, higher 67% of the time
- Price got back above its 50-day average within 30 days in 93% of them

Similar days: 2017-01-02, 2018-07-30, 2018-11-04, 2019-09-14, 2019-10-19, 2020-01-08, 2022-10-16, 2022-12-11, 2023-10-11, 2024-09-17, 2024-10-25, 2025-04-05, 2025-05-06, 2026-03-29, 2026-07-03

> [!warning] History, not a forecast
> Tested walk-forward from 2019, these readings didn't predict the next month: when they said "higher 50-75% of the time", the price was higher only about half the time (BTC: 51%). See [[Lesson - Similar past days were a coin flip]].

## How to read this
- [[Similar past markets]] are matched on all four measures at once, by how unusual each is versus history. 15 cases is a small sample; treat a lopsided result as a lead, not a forecast.
- If the analogs keep disagreeing with the bot, write it up in the [[Ideas inbox]] so the next review can test it properly.

More history: [[Market data]] · [[Signal stats]] · Concepts: [[Market regime]] · [[Market sentiment]] · [[Lesson - Few independent cases]]

---
Built by `bot/market.py` from daily closes in `data/history/`. Context for reviews, not a trading rule. See [[How the bot learns]].
