---
type: index
updated: "2026-12-24 00:33 UTC"
tags: [agent, hub]
---
# Agent leaderboard

All 20 methods from the [[Strategy shootout (Dec 2026)]], plus six newer [[Team agents]], trade their own $10,000 paper account every day. They're a live experiment: the real bot only follows [[Twin Trend]], and an agent only gets near it through a tested review ([[How the bot learns]]).

**[[Twin Trend]] (the bot):** paper account $10,000.00 (+0.0%).

| Agent | Family | Signal | Winning votes (365d) | Paper since start | Last 365 days (sim.) | Worst drop (365d) | Tests passed |
|---|---|---|---|---|---|---|---|
| [[Twin Trend, bigger risk budget agent\|Twin Trend, bigger risk budget]] | Simulation-tested | out | 7/20 | +0.0% | +21.1% | -21.3% | lost to Twin Trend |
| [[Funding-rate guard agent\|Funding-rate guard]] | New data | out | 2/11 | +0.0% | +14.9% | -19.2% | lost to Twin Trend |
| [[Fear & Greed trend agent\|Fear & Greed trend]] | New data | out | 2/10 | +0.0% | +12.4% | -19.2% | lost to Twin Trend |
| [[Time-series momentum agent\|Time-series momentum]] | Trend | out | 7/23 | -3.3% | +11.0% | -17.6% | 4/6 |
| [[Twin Trend + halving filter agent\|Twin Trend + halving filter]] | Candidate | out | 7/20 | +0.0% | +10.5% | -8.6% | beat Twin Trend |
| [[Moving-average filter agent\|Moving-average filter]] | Trend | out | 3/13 | +0.0% | +8.6% | -16.9% | 1/6 |
| [[MVRV valuation bands agent\|MVRV valuation bands]] | On-chain | in | 0/0 | +4.9% | +3.3% | -12.8% | 5/6 |
| [[Buy after deep crashes agent\|Buy after deep crashes]] | Mean reversion | out | 1/1 | -2.9% | +1.9% | -17.6% | 0/6 |
| [[Moving-average crossover agent\|Moving-average crossover]] | Trend | out | 2/5 | +0.0% | +1.5% | -19.8% | 5/6 |
| [[Conviction sizing agent\|Conviction sizing]] | Team | in | 4/23 | -2.3% | +1.0% | -13.0% | lost to Twin Trend |
| [[Halving cycle agent\|Halving cycle]] | Calendar | out | 0/0 | +0.0% | +0.0% | +0.0% | 5/6 |
| [[Majority vote agent\|Majority vote]] | Team | out | 4/17 | +0.0% | -0.9% | -9.5% | lost to Twin Trend |
| [[Multi-length trend vote agent\|Multi-length trend vote]] | Trend | in | 3/24 | -3.6% | -1.5% | -17.1% | 5/6 |
| [[Twin Trend + bubble brake agent\|Twin Trend + bubble brake]] | Simulation-tested | out | 3/13 | +0.0% | -2.7% | -17.0% | lost to Twin Trend |
| [[Stablecoin liquidity trend agent\|Stablecoin liquidity trend]] | New data | out | 2/7 | +0.0% | -4.9% | -19.2% | lost to Twin Trend |
| [[Market mood switch agent\|Market mood switch]] | Team | in | 2/8 | -5.0% | -6.1% | -20.6% | lost to Twin Trend |
| [[RSI dip-buying in uptrends agent\|RSI dip-buying in uptrends]] | Mean reversion | out | 0/1 | +0.0% | -8.6% | -11.4% | 1/6 |
| [[Team vote agent\|Team vote]] | Team | in | 2/5 | -3.9% | -12.2% | -15.2% | lost to Twin Trend |
| [[ETH-BTC rotation agent\|ETH-BTC rotation]] | Cross-asset | out | 3/10 | -2.9% | -12.8% | -21.4% | 1/6 |
| [[Adaptive moving average (KAMA) agent\|Adaptive moving average (KAMA)]] | Trend | out | 4/22 | -1.3% | -13.6% | -22.6% | 2/6 |
| [[Donchian breakout agent\|Donchian breakout]] | Trend | out | 0/3 | +0.0% | -16.9% | -16.9% | 3/6 |
| [[MACD agent\|MACD]] | Trend | in | 4/12 | -18.9% | -17.0% | -36.8% | 3/6 |
| [[Bollinger band reversion agent\|Bollinger band reversion]] | Mean reversion | out | 2/4 | -12.7% | -25.9% | -40.1% | 1/6 |
| [[Hash-rate ribbon agent\|Hash-rate ribbon]] | On-chain | out | 5/11 | +0.0% | -26.3% | -33.9% | 0/6 |
| [[Active-address momentum agent\|Active-address momentum]] | On-chain | in | 5/11 | -13.4% | -30.5% | -45.9% | 1/6 |
| [[Low-volatility regime agent\|Low-volatility regime]] | Volatility | out | 2/4 | -5.6% | -34.6% | -41.1% | 1/6 |
| [[Volatility targeting agent\|Volatility targeting]] | Volatility | in | 0/0 | -8.7% | -37.4% | -45.6% | 1/6 |
| [[Fear & Greed contrarian agent\|Fear & Greed contrarian]] | New data | in | 0/0 | -12.6% | -46.2% | -55.7% | lost to Twin Trend |
| [[Turn of the month agent\|Turn of the month]] | Calendar | in | 4/11 | -10.3% | -49.3% | -58.4% | 4/6 |
| [[Exchange net flows agent\|Exchange net flows]] | On-chain | in | 0/0 | -13.4% | -51.8% | -60.3% | 1/6 |
| [[Day-of-week agent\|Day-of-week]] | Calendar | in | 21/51 | -20.6% | -57.7% | -64.0% | 0/6 |

"Last 365 days" replays each agent's exact rules over the past year with costs, so it means something from day one; "paper since start" is the live record. A year is short: don't crown a winner from this table alone ([[Lesson - Few independent cases]], [[Overfitting]]).

Website: https://michael6741.github.io/agents.html
