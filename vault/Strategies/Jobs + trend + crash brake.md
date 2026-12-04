---
type: strategy
status: paper-trial
date: 2026-12-04
tags: [strategy, stocks, macro, simulation]
code: bot/stocks_agents.py (crash_brake)
---
# Jobs + trend + crash brake

**Rule:** hold the S&P 500. Step into T-bills when (a) its price is below its 200 or 250-day average **and** unemployment is rising ([[Jobs + trend]]), or (b) it fell more than 8-10% in 20 trading days while its volatility is above 30% (a crash too fast for monthly jobs data). After (b), buy back once the price is above its 50-day average. Decided every trading day.

**Why:** Jobs + trend sells only in recessions, which saved it in 2000-2009, but it rode the March 2020 crash all the way down because jobs data comes out a month late. The brake catches those.

**Evidence** ([[Simulation lab (Dec 2026)]]): beat holding the market on risk in 88% of reshuffled histories and 74% of made-up economies, in every flavor of economy. Real 1990-2026 (never seen): 11.3%/yr, Sharpe 0.67, worst drop -27% (market 11.0%, 0.52, -55%; Jobs + trend 11.6%, 0.63, -34%). Stock agents' walk-forward 2011-2026: 11.6%/yr, Sharpe 0.85, worst drop -24% vs the S&P 500's 13.7%, 0.84, -34%.

**Status:** paper agent [[Jobs + trend + crash brake (stock agent)]], on trial. Not eligible to become the stock champion until the owner says so. Review: [[2026-12-04 Simulation lab review]].
