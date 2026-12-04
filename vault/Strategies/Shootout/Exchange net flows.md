---
type: strategy
family: "On-chain"
status: "rejected"
tests_passed: 1
settings: '{"n": 90}'
cagr_2019_2026: 0.268
sharpe_2019_2026: 0.82
max_drawdown: -0.65
luck_p: 0.336
tested: 2026-12-03
source: "[[Strategy shootout (Dec 2026)]]"
tags: [strategy, shootout]
---
# Exchange net flows

Method 19 of 20 in the [[Strategy shootout (Dec 2026)]]. Family: On-chain. Settings picked on 2011 to 2018 data: `{"n": 90}`.

**Verdict: rejected, passed 1 of 6 tests.**
- Passed: Crash protection
- Failed: Out of sample, Walk-forward, Nearby settings, Triple costs, Luck test

## Numbers, 2019 to May 2026 (not used for tuning)
- Yearly return 27% · Sharpe 0.82 · worst drop -65%
- Holding [[Bitcoin]] over the same window: 51%/yr, Sharpe 0.98, worst drop -77%
- Walk-forward Sharpe 0.82 · triple-cost Sharpe 0.73 · one-day-late return 29%/yr
- Luck test p = 0.34 (lower is better, under 0.10 passes) · in the market 50% of the time · 10.4 trades a year

## Crashes
| Crash | This method | Holding BTC |
|---|---|---|
| [[2011 bubble burst]] | +0% | -91% |
| [[Mt. Gox collapse (2014)]] | +0% | -83% |
| [[2018 crypto winter]] | +12% | -84% |
| [[Covid crash (March 2020)]] | +0% | -52% |
| [[2022 Terra-Luna collapse]] | -64% | -76% |

## What it taught
MVRV was the best on raw return, but the free on-chain data stopped in May 2026, so a live bot can't use it without a paid feed.

Compared with: [[Twin Trend]] (what the bot trades) · Agent: [[Exchange net flows agent]]

Concepts: [[On-chain data]] · [[Paid on-chain data for MVRV]]
Tests: [[Out-of-sample test]] · [[Walk-forward test]] · [[Parameter sensitivity]] · [[Stress test]] · [[Luck test]] · [[Drawdown]] · [[Monte Carlo test]] · [[Sharpe ratio]] · [[Yearly return (CAGR)]]

<!-- web -->
Database: [[Findings - Exchange net flows]] · Indicators: [[Exchange net flow]]
