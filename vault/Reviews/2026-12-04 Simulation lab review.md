---
type: review
date: 2026-12-04
decision: "Twin Trend and the Alpaca accounts unchanged; 4 simulation-tested paper agents added; Donchian agent slowed to 100/20"
tags: [review, simulation]
---
# 2026-12-04 Simulation lab review

**Question:** which rules still work across thousands of possible market histories, not just the one we lived through?
**Tested:** 4,423 rules (including 4,000 randomly generated and 9 new families) across 1,600 simulated histories: reshuffled real history and made-up economies with recessions, inflation, crashes and bubbles. Survivors checked on real years they never saw. Full numbers: [[Simulation lab (Dec 2026)]].
**Result:**
- Stocks: **Jobs + trend + crash brake passed everything**, including beating [[Jobs + trend]] on risk in real 1990-2026 data. It still made about 2 points a year less than the S&P 500 since 2011, with a third less drop. **Two of three alarms** was the most robust in simulations, with the smallest drops, but trails the market on return. Leverage failed everywhere.
- Crypto: **nothing beat [[Twin Trend]]**; the simulations back it as one of the most robust rules. Twin Trend + bubble brake had the smallest drops; Twin Trend with a 100% risk budget made the most but risks very deep drops.
- Overfitting measured: picking on real history predicted the future almost not at all (0.04 rank correlation); picking on simulations did (0.60).
**Decision:**
- Added paper agents: [[Jobs + trend + crash brake (stock agent)|Jobs + trend + crash brake]] and [[Two of three alarms (stock agent)|Two of three alarms]] (on trial: the champion review skips them), [[Twin Trend + bubble brake agent|Twin Trend + bubble brake]] and [[Twin Trend, bigger risk budget agent|Twin Trend, bigger risk budget]].
- [[Donchian breakout agent|Donchian breakout]] changed from 20/10 to 100/20 days.
- No change to [[Twin Trend]], the real bot, or what the Alpaca accounts follow. If Jobs + trend + crash brake keeps up on paper, the owner can decide to let the stock champion review consider it.
Lessons: [[Lesson - One history is one roll of the dice]] · [[Lesson - Slow trend rules survive more worlds]] · [[Lesson - Leverage breaks in bad economies]] · [[Lesson - Two coins and a risk budget beat any one signal]]
