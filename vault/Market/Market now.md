---
type: "market"
updated: "2026-12-23 09:33 UTC"
tags: [market]
---
# Market now

> Rebuilt by the bot every hour. Context only: [[Twin Trend]]'s rules make every trade, and this note can't change them.

- Crypto [[Fear and Greed index]]: **10 (Extreme Fear)**. 0 is extreme fear, 100 extreme greed.

## [[BTC]] on 2026-12-22: [[Bear market]], [[2025-26 bear market]]
| Measure | Now | Higher than this share of past days |
|---|---|---|
| [[50-day moving average\|distance from 50-day average]] | -18% | 8% |
| [[Volatility\|30-day volatility (yearly)]] | 80% | 70% |
| [[All-time high\|drop from all-time high]] | -62% | 30% |
| [[Momentum\|90-day change]] | -43% | 5% |

**The 15 most similar past days** (at least a month apart) were followed by:
- Next 30 days: median +2%, higher 67% of the time (all days: 56%), range -19% to +48%
- Next 90 days: median -7%, higher 47% of the time
- Price got back above its 50-day average within 30 days in 47% of them

Similar days: 2013-07-02, 2014-02-25, 2014-04-09, 2014-05-11, 2014-09-25, 2015-01-11, 2018-03-28, 2018-05-23, 2018-06-22, 2018-08-10, 2019-09-24, 2019-12-19, 2022-05-11, 2022-07-07, 2026-02-05

> [!warning] History, not a forecast
> Tested walk-forward from 2019, these readings didn't predict the next month: when they said "higher 50-75% of the time", the price was higher only about half the time (BTC: 51%). See [[Lesson - Similar past days were a coin flip]].

## [[ETH]] on 2026-12-22: [[Bear market]], [[2025-26 bear market]]
| Measure | Now | Higher than this share of past days |
|---|---|---|
| [[50-day moving average\|distance from 50-day average]] | -10% | 25% |
| [[Volatility\|30-day volatility (yearly)]] | 76% | 46% |
| [[All-time high\|drop from all-time high]] | -68% | 25% |
| [[Momentum\|90-day change]] | -42% | 7% |

**The 15 most similar past days** (at least a month apart) were followed by:
- Next 30 days: median -8%, higher 40% of the time (all days: 54%), range -53% to +62%
- Next 90 days: median -16%, higher 36% of the time
- Price got back above its 50-day average within 30 days in 60% of them

Similar days: 2016-12-28, 2018-07-23, 2018-09-02, 2018-10-10, 2018-11-15, 2019-08-26, 2019-10-06, 2022-06-09, 2022-08-28, 2022-12-09, 2025-03-22, 2025-04-21, 2026-03-09, 2026-06-15, 2026-11-22

> [!warning] History, not a forecast
> Tested walk-forward from 2019, these readings didn't predict the next month: when they said "higher 50-75% of the time", the price was higher only about half the time (BTC: 51%). See [[Lesson - Similar past days were a coin flip]].

## How to read this
- [[Similar past markets]] are matched on all four measures at once, by how unusual each is versus history. 15 cases is a small sample; treat a lopsided result as a lead, not a forecast.
- If the analogs keep disagreeing with the bot, write it up in the [[Ideas inbox]] so the next review can test it properly.

More history: [[Market data]] · [[Signal stats]] · Concepts: [[Market regime]] · [[Market sentiment]] · [[Lesson - Few independent cases]]

---
Built by `bot/market.py` from daily closes in `data/history/`. Context for reviews, not a trading rule. See [[How the bot learns]].
