---
type: strategy
status: paper test (stock agents "jobs" and "jobs2")
tags: [strategy, stocks, macro]
---
# Jobs + trend

**Rule:** hold the S&P 500. Step into T-bills only when BOTH its price is below its 150-250 day average AND the unemployment rate is above its own average of the past 6-12 months. Checked weekly. Unemployment counts from 40 days after the month it describes, so the rule never uses a number before it was published.

**Variant:** risk-matched (about 1.5x): when in, half SPY and half SSO (a 2x S&P 500 fund), so its ups and downs roughly match holding the market.

**Why it might work:** most price dips are not recessions. A dip with rising unemployment usually is, and recessions are when stocks fall hardest (2001, 2008).

**Evidence:** [[Beat the S&P 500 study (Dec 2026)]]. Passed all 7 tests on 1990-2026 after being designed on 1927-1989. But nearly all of its edge came in 2000-2009, the 2020 crash was too quick for it, and it lagged the S&P 500 over 2016-2026.

**Agents:** "Jobs + trend" and "Jobs + trend 1.5x" in the [[Stock brain]].
Concepts: [[Market regime]] · [[Out-of-sample test]] · [[Lesson - Jobs data tells a dip from a recession]]

**Follow-up (2026-12-04):** the [[Simulation lab (Dec 2026)]] added a fast crash exit for crashes jobs data is too slow for: [[Jobs + trend + crash brake]]. It beat this rule on risk in simulations and in real 1990-2026 data.
