---
type: review
date: 2026-12-03
decision: "keep Twin Trend for now; halving filter passed and awaits an owner decision"
tags: [review]
---
# 2026-12-03 Ideas inbox review

**Question:** do any of the four inbox ideas improve [[Twin Trend]]?
**Tested:** each idea at several nearby settings, 2019 onward, with triple costs, trading a day late and the 2019-22 / 2023-26 halves. Full numbers: [[Ideas inbox review (Dec 2026)]].
**Result:**
- [[Faster exit in crashes]]: **tested-worse.** The best variant added only 0.06 Sharpe, and trailing stops hurt.
- [[Halving cycle as a filter]]: **tested-better.** Holding 50% from day 450-540 after a halving cleared the bar (Sharpe 1.52 vs 1.41, worst drop -21% vs -37%, better with triple costs and a day late) and cut the worst drop in all four halving cycles. But it costs about 9 points a year of return, rests on four halvings, and was weaker in 2023-26.
- [[Paid on-chain data for MVRV]]: **tested-worse.** No MVRV rule helped. The free feed is current again, so there's nothing to buy.
- [[Similar past markets as a vote]]: **tested-worse.** The analogs didn't predict the next 30 days.

**Decision:** no change to `bot/strategy.py` yet. The halving filter technically clears the bar. It's a choice between more return and smaller crashes, and with only four cases it should be the owner's call, not automatic.
**Follow-ups:**
- Owner: decide whether to switch on "hold 50% from day 540 after a halving". It would apply **right now**: day 540 after the April 2024 halving was 2025-10-12, about when the current bear market began. It would stay on until the next halving (about April 2028). With Twin Trend in cash today it changes nothing yet; it would halve any buy before 2028.
- If it's switched on, run it as a paper agent alongside Twin Trend first.
- Consider a caveat in [[Market now]] that the analog section isn't predictive.

**Owner decision (2026-12-03):** test first. Running live as [[Twin Trend + halving filter agent]] with its own $10,000 paper account, next to [[Twin Trend]]. The real bot is unchanged.
