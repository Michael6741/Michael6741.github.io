---
type: "market"
updated: "2026-12-24 04:33 UTC"
tags: [market]
---
# Market now

> Rebuilt by the bot every hour. Context only: [[Twin Trend]]'s rules make every trade, and this note can't change them.

- Crypto [[Fear and Greed index]]: **13 (Extreme Fear)**. 0 is extreme fear, 100 extreme greed.

## [[BTC]] on 2026-12-23: [[Bear market]], [[2025-26 bear market]]
| Measure | Now | Higher than this share of past days |
|---|---|---|
| [[50-day moving average\|distance from 50-day average]] | -19% | 7% |
| [[Volatility\|30-day volatility (yearly)]] | 77% | 69% |
| [[All-time high\|drop from all-time high]] | -62% | 28% |
| [[Momentum\|90-day change]] | -44% | 4% |

**The 15 most similar past days** (at least a month apart) were followed by:
- Next 30 days: median +2%, higher 67% of the time (all days: 56%), range -23% to +48%
- Next 90 days: median -9%, higher 40% of the time
- Price got back above its 50-day average within 30 days in 53% of them

Similar days: 2013-07-02, 2014-02-25, 2014-04-09, 2014-05-11, 2014-09-25, 2015-01-11, 2018-04-11, 2018-05-23, 2018-06-22, 2018-08-10, 2018-11-19, 2019-09-26, 2019-12-19, 2022-05-11, 2022-07-07

> [!warning] History, not a forecast
> Tested walk-forward from 2019, these readings didn't predict the next month: when they said "higher 50-75% of the time", the price was higher only about half the time (BTC: 51%). See [[Lesson - Similar past days were a coin flip]].

## [[ETH]] on 2026-12-23: [[Bear market]], [[2025-26 bear market]]
| Measure | Now | Higher than this share of past days |
|---|---|---|
| [[50-day moving average\|distance from 50-day average]] | -10% | 25% |
| [[Volatility\|30-day volatility (yearly)]] | 74% | 43% |
| [[All-time high\|drop from all-time high]] | -68% | 25% |
| [[Momentum\|90-day change]] | -43% | 7% |

**The 15 most similar past days** (at least a month apart) were followed by:
- Next 30 days: median +2%, higher 53% of the time (all days: 54%), range -44% to +46%
- Next 90 days: median -6%, higher 43% of the time
- Price got back above its 50-day average within 30 days in 73% of them

Similar days: 2016-12-28, 2018-03-28, 2018-07-23, 2018-09-04, 2018-10-25, 2019-02-05, 2019-08-26, 2019-10-06, 2019-12-22, 2022-06-09, 2022-12-09, 2025-04-04, 2026-03-10, 2026-06-15, 2026-11-22

> [!warning] History, not a forecast
> Tested walk-forward from 2019, these readings didn't predict the next month: when they said "higher 50-75% of the time", the price was higher only about half the time (BTC: 51%). See [[Lesson - Similar past days were a coin flip]].

## How to read this
- [[Similar past markets]] are matched on all four measures at once, by how unusual each is versus history. 15 cases is a small sample; treat a lopsided result as a lead, not a forecast.
- If the analogs keep disagreeing with the bot, write it up in the [[Ideas inbox]] so the next review can test it properly.

More history: [[Market data]] · [[Signal stats]] · Concepts: [[Market regime]] · [[Market sentiment]] · [[Lesson - Few independent cases]]

---
Built by `bot/market.py` from daily closes in `data/history/`. Context for reviews, not a trading rule. See [[How the bot learns]].
