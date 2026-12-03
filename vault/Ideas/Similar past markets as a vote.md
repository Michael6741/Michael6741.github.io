---
type: idea
status: tested-worse
added: 2026-12-03
source: "[[Market now]]"
tags: [idea]
---
# Similar past markets as a vote

[[Market now]] finds the 15 past days most like today and reports what happened next. Idea: when those analogs were strongly positive (say higher a month later 75%+ of the time) while the price is still below its 50-day average, let [[Twin Trend]] take a small starter position before the trend turns on. When they're strongly negative, cut the position early.

**What would prove it wrong:** in a walk-forward test (analogs found only from earlier data), it doesn't beat Twin Trend after costs, or it adds whipsaws. The [[Signal stats]] note warns that most patterns are weaker than they look because neighbouring days overlap.

To test against: [[Twin Trend]] · How: [[Backtesting]] · [[Out-of-sample test]] · [[Stress test]]

## Result (2026-12-03)
**tested-worse.** Walk-forward analogs almost never gave a strong reading, and when they did they didn't predict the next 30 days. Days whose analogs said 50-75% higher were a coin flip (51%). See [[Lesson - Similar past days were a coin flip]].

Review: [[2026-12-03 Ideas inbox review]] · numbers: [[Ideas inbox review (Dec 2026)]]
