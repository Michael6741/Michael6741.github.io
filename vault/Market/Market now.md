---
type: "market"
updated: "2027-01-02 09:33 UTC"
tags: [market]
---
# Market now

> Rebuilt by the bot every hour. Context only: [[Twin Trend]]'s rules make every trade, and this note can't change them.

- Crypto [[Fear and Greed index]]: **12 (Extreme Fear)**. 0 is extreme fear, 100 extreme greed.

## [[BTC]] on 2027-01-01: [[Bear market]], [[2025-26 bear market]]
| Measure | Now | Higher than this share of past days |
|---|---|---|
| [[50-day moving average\|distance from 50-day average]] | -11% | 17% |
| [[Volatility\|30-day volatility (yearly)]] | 67% | 59% |
| [[All-time high\|drop from all-time high]] | -62% | 28% |
| [[Momentum\|90-day change]] | -44% | 4% |

**The 15 most similar past days** (at least a month apart) were followed by:
- Next 30 days: median +2%, higher 60% of the time (all days: 56%), range -28% to +57%
- Next 90 days: median -11%, higher 33% of the time
- Price got back above its 50-day average within 30 days in 67% of them

Similar days: 2013-07-02, 2014-04-09, 2014-05-13, 2014-08-31, 2014-10-16, 2018-03-28, 2018-05-29, 2018-08-08, 2019-09-26, 2019-12-19, 2021-07-20, 2022-05-13, 2022-06-12, 2022-07-16, 2022-08-26

> [!warning] History, not a forecast
> Tested walk-forward from 2019, these readings didn't predict the next month: when they said "higher 50-75% of the time", the price was higher only about half the time (BTC: 51%). See [[Lesson - Similar past days were a coin flip]].

## [[ETH]] on 2027-01-01: [[Bear market]], [[2025-26 bear market]]
| Measure | Now | Higher than this share of past days |
|---|---|---|
| [[50-day moving average\|distance from 50-day average]] | -2% | 42% |
| [[Volatility\|30-day volatility (yearly)]] | 61% | 26% |
| [[All-time high\|drop from all-time high]] | -68% | 25% |
| [[Momentum\|90-day change]] | -42% | 7% |

**The 15 most similar past days** (at least a month apart) were followed by:
- Next 30 days: median +10%, higher 67% of the time (all days: 53%), range -51% to +58%
- Next 90 days: median +19%, higher 67% of the time
- Price got back above its 50-day average within 30 days in 93% of them

Similar days: 2017-01-02, 2018-07-30, 2018-11-05, 2019-09-14, 2019-10-22, 2020-01-08, 2022-10-16, 2022-12-11, 2023-10-11, 2024-09-18, 2024-10-25, 2025-04-05, 2025-05-06, 2026-03-29, 2026-07-09

> [!warning] History, not a forecast
> Tested walk-forward from 2019, these readings didn't predict the next month: when they said "higher 50-75% of the time", the price was higher only about half the time (BTC: 51%). See [[Lesson - Similar past days were a coin flip]].

## How to read this
- [[Similar past markets]] are matched on all four measures at once, by how unusual each is versus history. 15 cases is a small sample; treat a lopsided result as a lead, not a forecast.
- If the analogs keep disagreeing with the bot, write it up in the [[Ideas inbox]] so the next review can test it properly.

More history: [[Market data]] · [[Signal stats]] · Concepts: [[Market regime]] · [[Market sentiment]] · [[Lesson - Few independent cases]]

---
Built by `bot/market.py` from daily closes in `data/history/`. Context for reviews, not a trading rule. See [[How the bot learns]].
