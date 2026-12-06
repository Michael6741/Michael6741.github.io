---
type: index
updated: "2026-12-06 07:34 UTC"
tags: [agent, hub]
---
# Agent leaderboard

All 20 methods from the [[Strategy shootout (Dec 2026)]], plus six newer [[Team agents]], trade their own $10,000 paper account every day. They're a live experiment: the real bot only follows [[Twin Trend]], and an agent only gets near it through a tested review ([[How the bot learns]]).

**[[Twin Trend]] (the bot):** paper account $10,000.00 (+0.0%).

| Agent | Family | Signal | Winning votes (365d) | Paper since start | Last 365 days (sim.) | Worst drop (365d) | Tests passed |
|---|---|---|---|---|---|---|---|
| [[Twin Trend, bigger risk budget agent\|Twin Trend, bigger risk budget]] | Simulation-tested | out | 7/20 | +0.0% | +21.1% | -21.3% | lost to Twin Trend |
| [[Time-series momentum agent\|Time-series momentum]] | Trend | out | 7/21 | +0.0% | +17.0% | -17.6% | 4/6 |
| [[Funding-rate guard agent\|Funding-rate guard]] | New data | out | 2/11 | +0.0% | +14.9% | -19.2% | lost to Twin Trend |
| [[Fear & Greed trend agent\|Fear & Greed trend]] | New data | out | 2/10 | +0.0% | +12.4% | -19.2% | lost to Twin Trend |
| [[Twin Trend + halving filter agent\|Twin Trend + halving filter]] | Candidate | out | 7/20 | +0.0% | +10.5% | -8.6% | beat Twin Trend |
| [[Moving-average filter agent\|Moving-average filter]] | Trend | out | 3/13 | +0.0% | +8.6% | -16.9% | 1/6 |
| [[Multi-length trend vote agent\|Multi-length trend vote]] | Trend | out | 3/24 | +0.0% | +2.2% | -17.1% | 5/6 |
| [[Buy after deep crashes agent\|Buy after deep crashes]] | Mean reversion | out | 1/1 | -2.9% | +1.9% | -17.6% | 0/6 |
| [[Moving-average crossover agent\|Moving-average crossover]] | Trend | out | 2/5 | +0.0% | +1.5% | -19.8% | 5/6 |
| [[Conviction sizing agent\|Conviction sizing]] | Team | out | 4/24 | -1.8% | +0.7% | -13.0% | lost to Twin Trend |
| [[Halving cycle agent\|Halving cycle]] | Calendar | out | 0/0 | +0.0% | +0.0% | +0.0% | 5/6 |
| [[Majority vote agent\|Majority vote]] | Team | out | 4/17 | +0.0% | -0.9% | -9.5% | lost to Twin Trend |
| [[Twin Trend + bubble brake agent\|Twin Trend + bubble brake]] | Simulation-tested | out | 3/13 | +0.0% | -2.7% | -17.0% | lost to Twin Trend |
| [[Stablecoin liquidity trend agent\|Stablecoin liquidity trend]] | New data | out | 2/7 | +0.0% | -4.9% | -19.2% | lost to Twin Trend |
| [[MVRV valuation bands agent\|MVRV valuation bands]] | On-chain | in | 0/0 | -2.4% | -5.5% | -5.5% | 5/6 |
| [[Market mood switch agent\|Market mood switch]] | Team | out | 2/9 | -4.5% | -7.3% | -18.5% | lost to Twin Trend |
| [[RSI dip-buying in uptrends agent\|RSI dip-buying in uptrends]] | Mean reversion | out | 0/1 | +0.0% | -8.6% | -11.4% | 1/6 |
| [[Team vote agent\|Team vote]] | Team | out | 2/5 | -2.6% | -10.6% | -13.8% | lost to Twin Trend |
| [[ETH-BTC rotation agent\|ETH-BTC rotation]] | Cross-asset | out | 3/10 | -2.9% | -12.8% | -21.4% | 1/6 |
| [[Adaptive moving average (KAMA) agent\|Adaptive moving average (KAMA)]] | Trend | out | 4/22 | +0.0% | -14.1% | -22.6% | 2/6 |
| [[Donchian breakout agent\|Donchian breakout]] | Trend | out | 0/3 | +0.0% | -16.9% | -16.9% | 3/6 |
| [[MACD agent\|MACD]] | Trend | out | 4/13 | -17.7% | -20.0% | -31.5% | 3/6 |
| [[Hash-rate ribbon agent\|Hash-rate ribbon]] | On-chain | out | 5/11 | +0.0% | -26.3% | -33.9% | 0/6 |
| [[Bollinger band reversion agent\|Bollinger band reversion]] | Mean reversion | in | 2/3 | -19.4% | -33.4% | -40.1% | 1/6 |
| [[Low-volatility regime agent\|Low-volatility regime]] | Volatility | out | 2/4 | -5.6% | -36.0% | -41.1% | 1/6 |
| [[Active-address momentum agent\|Active-address momentum]] | On-chain | in | 5/11 | -19.4% | -36.4% | -45.9% | 1/6 |
| [[Volatility targeting agent\|Volatility targeting]] | Volatility | in | 0/0 | -11.3% | -40.7% | -45.6% | 1/6 |
| [[Fear & Greed contrarian agent\|Fear & Greed contrarian]] | New data | in | 0/0 | -18.7% | -51.8% | -55.7% | lost to Twin Trend |
| [[Turn of the month agent\|Turn of the month]] | Calendar | in | 5/11 | -19.4% | -54.6% | -58.4% | 4/6 |
| [[Exchange net flows agent\|Exchange net flows]] | On-chain | in | 0/0 | -19.4% | -56.8% | -60.3% | 1/6 |
| [[Day-of-week agent\|Day-of-week]] | Calendar | out | 20/52 | -19.5% | -59.4% | -61.9% | 0/6 |

"Last 365 days" replays each agent's exact rules over the past year with costs, so it means something from day one; "paper since start" is the live record. A year is short: don't crown a winner from this table alone ([[Lesson - Few independent cases]], [[Overfitting]]).

Website: https://michael6741.github.io/agents.html
