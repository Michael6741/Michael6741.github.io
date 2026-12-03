---
type: idea
status: tested-worse
added: 2026-12-03
source: "[[Twin Trend]] known weak spots"
tags: [idea]
---
# Faster exit in crashes

Would a second, faster exit (for example price falls 15% below the 50-day average) cut losses in crashes like 2022, where Twin Trend still lost about 35%? Watch for more whipsaws.

To test against: [[Twin Trend]] · How: [[Backtesting]] · [[Out-of-sample test]] · [[Stress test]]

## Result (2026-12-03)
**tested-worse.** No faster exit cleared the bar. The best (sit out 10 days after a 10% one-day fall) added only 0.06 Sharpe, and trailing stops hurt by selling dips inside uptrends. The 50-day filter is already the crash exit. See [[Lesson - Extra stops added little to a trend filter]].

Review: [[2026-12-03 Ideas inbox review]] · numbers: [[Ideas inbox review (Dec 2026)]]
