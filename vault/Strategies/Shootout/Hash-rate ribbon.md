---
type: strategy
family: "On-chain"
status: "rejected"
tests_passed: 0
settings: '{"fast": 14, "slow": 60}'
cagr_2019_2026: 0.441
sharpe_2019_2026: 0.94
max_drawdown: -0.79
luck_p: 0.246
tested: 2026-12-03
source: "[[Strategy shootout (Dec 2026)]]"
tags: [strategy, shootout]
---
# Hash-rate ribbon

Method 18 of 20 in the [[Strategy shootout (Dec 2026)]]. Family: On-chain. Settings picked on 2011 to 2018 data: `{"fast": 14, "slow": 60}`.

**Verdict: rejected, passed 0 of 6 tests.**
- Passed: none
- Failed: Out of sample, Walk-forward, Nearby settings, Triple costs, Luck test, Crash protection

## Numbers, 2019 to May 2026 (not used for tuning)
- Yearly return 44% · Sharpe 0.94 · worst drop -79%
- Holding [[Bitcoin]] over the same window: 51%/yr, Sharpe 0.98, worst drop -77%
- Walk-forward Sharpe 0.79 · triple-cost Sharpe 0.85 · one-day-late return 47%/yr
- Luck test p = 0.25 (lower is better, under 0.10 passes) · in the market 77% of the time · 16.1 trades a year

## Crashes
| Crash | This method | Holding BTC |
|---|---|---|
| [[2011 bubble burst]] | -65% | -91% |
| [[Mt. Gox collapse (2014)]] | -83% | -83% |
| [[2018 crypto winter]] | -67% | -84% |
| [[Covid crash (March 2020)]] | -52% | -52% |
| [[2022 Terra-Luna collapse]] | -79% | -76% |

## What it taught
MVRV was the best on raw return, but the free on-chain data stopped in May 2026, so a live bot can't use it without a paid feed.

Compared with: [[Twin Trend]] (what the bot trades) · Agent: [[Hash-rate ribbon agent]]

Concepts: [[On-chain data]] · [[Paid on-chain data for MVRV]]
Tests: [[Out-of-sample test]] · [[Walk-forward test]] · [[Parameter sensitivity]] · [[Stress test]] · [[Luck test]] · [[Drawdown]] · [[Monte Carlo test]] · [[Sharpe ratio]] · [[Yearly return (CAGR)]]

<!-- web -->
Database: [[Findings - Hash-rate ribbon]] · Indicators: [[Hash rate]]
