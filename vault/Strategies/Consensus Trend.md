---
type: strategy
family: "Trend (combined)"
status: "runner-up"
tests_passed: 6
settings: '{"tv": 0.4, "lb": 90, "assets": ["BTC", "ETH"], "tilt": true}'
cagr_2019_2026: 0.362
sharpe_2019_2026: 1.27
max_drawdown: -0.36
luck_p: 0.037
tested: 2026-12-03
source: "[[Strategy shootout (Dec 2026)]]"
tags: [strategy]
---
# Consensus Trend

Built from the strongest survivors of the [[Strategy shootout (Dec 2026)]]. For [[Bitcoin|BTC]] and ETH it averages four trend votes ([[Time-series momentum]] over about 3 months, a 20/100-day [[Moving-average crossover]], a 50-day [[Donchian breakout]] and a [[Multi-length trend vote]]), sizes to a 40% yearly volatility budget, tilts toward the stronger coin, and uses the same 10% fee guard as [[Twin Trend]].

**Verdict: runner-up. Passed all 6 tests, but lost to Twin Trend, so the bot did not switch.**

- 2019 to May 2026: 36%/yr, Sharpe 1.27, worst drop -36%, luck p = 0.04
- Full 2011 to 2026: 55%/yr vs Twin Trend 80%/yr
- Moves with Twin Trend (correlation 0.79), so splitting money between them added little.
- In the crash going on now (Oct 2025 onward) it was down 24% while Twin Trend was up 12%.

Concepts: [[Trend following]] · [[Volatility targeting]] · [[Correlation]] · [[Diversification]] · [[Lesson - Simpler beat fancier]]

Why it matters: it's the bar any new idea has to clear too. See [[How the bot learns]].
