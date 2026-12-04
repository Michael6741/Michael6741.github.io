---
type: research
date: 2026-12-03
report: "https://claude.ai/artifact/JJQAc3SCJxJgojQ3fnNP1k"
tags: [research]
---
# Strategy shootout (Dec 2026)

20 trading methods on [[Bitcoin]] daily prices from January 2011 to December 2026, all through the same six tests. Settings picked on 2011 to 2018 only; judged on 2019 to May 2026. Full report: https://claude.ai/artifact/JJQAc3SCJxJgojQ3fnNP1k

## The six tests
Concepts: [[Backtesting]] · [[Out-of-sample test]] · [[Walk-forward test]] · [[Parameter sensitivity]] · [[Stress test]] · [[Luck test]] · [[Monte Carlo test]] · [[Sharpe ratio]]

1. **Out of sample.** Beats holding on return per unit of risk in 2019 to 2026.
2. **Walk-forward.** Still beats holding when re-tuned each January on earlier data only.
3. **Nearby settings.** At least 60% of nearby settings also beat holding.
4. **Triple costs.** Still beats holding with triple fees and slippage.
5. **Luck test.** Timing beats 300 randomly shifted copies of itself (p under 0.10).
6. **Crash protection.** Smaller worst drop than holding.

## Scorecard
| Method | Family | Passed | Verdict |
|---|---|---|---|
| [[Moving-average filter]] | Trend | 1/6 | rejected |
| [[Moving-average crossover]] | Trend | 5/6 | candidate |
| [[Donchian breakout]] | Trend | 3/6 | weak |
| [[Time-series momentum]] | Trend | 4/6 | weak |
| [[Multi-length trend vote]] | Trend | 5/6 | candidate |
| [[MACD]] | Trend | 3/6 | weak |
| [[Adaptive moving average (KAMA)]] | Trend | 2/6 | rejected |
| [[RSI dip-buying in uptrends]] | Mean reversion | 1/6 | rejected |
| [[Bollinger band reversion]] | Mean reversion | 1/6 | rejected |
| [[Buy after deep crashes]] | Mean reversion | 0/6 | rejected |
| [[Volatility targeting]] | Volatility | 1/6 | rejected |
| [[Low-volatility regime]] | Volatility | 1/6 | rejected |
| [[Day-of-week]] | Calendar | 0/6 | rejected |
| [[Halving cycle]] | Calendar | 5/6 | candidate |
| [[Turn of the month]] | Calendar | 4/6 | weak |
| [[MVRV valuation bands]] | On-chain | 5/6 | candidate |
| [[Active-address momentum]] | On-chain | 1/6 | rejected |
| [[Hash-rate ribbon]] | On-chain | 0/6 | rejected |
| [[Exchange net flows]] | On-chain | 1/6 | rejected |
| [[ETH-BTC rotation]] | Cross-asset | 1/6 | rejected |
| [[Consensus Trend]] | New, combined | 6/6 | runner-up |

## Takeaways
- Trend-following works in crypto; buying dips doesn't.
- No single method passed all six. The combined [[Consensus Trend]] did, but [[Twin Trend]] still beat it.
- Holding beat everything on raw return; see [[Holding (benchmark)]].
- Data: Coin Metrics community dataset plus Yahoo Finance. On-chain data stops 2026-05-23.

Review that came out of it: [[2026-12-03 Shootout review]]
