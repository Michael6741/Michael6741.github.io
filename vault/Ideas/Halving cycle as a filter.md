---
type: idea
status: testing-live
added: 2026-12-03
source: "[[Strategy shootout (Dec 2026)]]"
tags: [idea]
---
# Halving cycle as a filter

The [[Halving cycle]] method passed 5 of 6 tests but failed the luck test (p = 0.16) because there have only been four halvings. Idea: use it only to cut [[Twin Trend]]'s risk budget late in the cycle, not to time entries. Risk: four data points.

To test against: [[Twin Trend]] · How: [[Backtesting]] · [[Out-of-sample test]] · [[Stress test]]

## Result (2026-12-03)
**tested-better.** Holding 50% of Twin Trend from day 450-540 after a halving until the next one cleared the bar: Sharpe 1.52 vs 1.41, worst drop -21% vs -37%, and better with triple costs and a day late. It cut the worst drop in all four halving cycles, but costs about 9 points a year of return and rests on four cases. Awaiting the owner's decision. See [[Lesson - Cycle timing cut drawdowns but cost return]].

Review: [[2026-12-03 Ideas inbox review]] · numbers: [[Ideas inbox review (Dec 2026)]]

**Owner decision (2026-12-03):** test first. Running live as [[Twin Trend + halving filter agent]] with its own $10,000 paper account, next to [[Twin Trend]]. The real bot is unchanged.
