---
type: index
updated: "2026-12-04 00:03 UTC"
tags: [agent, hub]
---
# Agent leaderboard

All 20 methods from the [[Strategy shootout (Dec 2026)]], plus six newer [[Team agents]], trade their own $10,000 paper account every day. They're a live experiment: the real bot only follows [[Twin Trend]], and an agent only gets near it through a tested review ([[How the bot learns]]).

**[[Twin Trend]] (the bot):** paper account $10,000.00 (+0.0%).

| Agent | Family | Signal | Winning votes (365d) | Paper since start | Last 365 days (sim.) | Worst drop (365d) | Tests passed |
|---|---|---|---|---|---|---|---|
| [[Funding-rate guard agent\|Funding-rate guard]] | New data | out | 2/11 | +0.0% | +14.9% | -19.2% | lost to Twin Trend |
| [[Fear & Greed trend agent\|Fear & Greed trend]] | New data | out | 2/10 | +0.0% | +12.4% | -19.2% | lost to Twin Trend |
| [[Time-series momentum agent\|Time-series momentum]] | Trend | out | 7/22 | +0.0% | +11.6% | -17.6% | 4/6 |
| [[Twin Trend + halving filter agent\|Twin Trend + halving filter]] | Candidate | out | 7/20 | +0.0% | +10.5% | -8.6% | beat Twin Trend |
| [[Moving-average filter agent\|Moving-average filter]] | Trend | out | 3/13 | +0.0% | +8.6% | -16.9% | 1/6 |
| [[Buy after deep crashes agent\|Buy after deep crashes]] | Mean reversion | out | 1/1 | -2.9% | +1.9% | -17.6% | 0/6 |
| [[Moving-average crossover agent\|Moving-average crossover]] | Trend | out | 2/5 | +0.0% | +1.5% | -19.8% | 5/6 |
| [[Halving cycle agent\|Halving cycle]] | Calendar | out | 0/0 | +0.0% | +0.0% | +0.0% | 5/6 |
| [[MVRV valuation bands agent\|MVRV valuation bands]] | On-chain | out | 0/0 | +0.0% | +0.0% | +0.0% | 5/6 |
| [[Conviction sizing agent\|Conviction sizing]] | Team | in | 4/22 | -0.1% | -0.1% | -13.8% | lost to Twin Trend |
| [[Multi-length trend vote agent\|Multi-length trend vote]] | Trend | out | 3/24 | +0.0% | -1.0% | -17.1% | 5/6 |
| [[Donchian breakout agent\|Donchian breakout]] | Trend | out | 3/9 | +0.0% | -6.5% | -17.4% | 3/6 |
| [[Market mood switch agent\|Market mood switch]] | Team | out | 3/12 | +0.0% | -7.0% | -11.8% | lost to Twin Trend |
| [[RSI dip-buying in uptrends agent\|RSI dip-buying in uptrends]] | Mean reversion | out | 0/1 | +0.0% | -8.6% | -11.4% | 1/6 |
| [[Team vote agent\|Team vote]] | Team | in | 2/4 | -0.3% | -11.1% | -12.2% | lost to Twin Trend |
| [[MACD agent\|MACD]] | Trend | in | 4/12 | -2.7% | -11.2% | -20.4% | 3/6 |
| [[ETH-BTC rotation agent\|ETH-BTC rotation]] | Cross-asset | out | 3/10 | -2.9% | -12.8% | -21.4% | 1/6 |
| [[Adaptive moving average (KAMA) agent\|Adaptive moving average (KAMA)]] | Trend | out | 4/23 | +0.0% | -18.2% | -23.1% | 2/6 |
| [[Bollinger band reversion agent\|Bollinger band reversion]] | Mean reversion | in | 2/3 | -2.7% | -18.4% | -26.5% | 1/6 |
| [[Active-address momentum agent\|Active-address momentum]] | On-chain | in | 5/11 | -2.7% | -22.0% | -33.7% | 1/6 |
| [[Hash-rate ribbon agent\|Hash-rate ribbon]] | On-chain | out | 5/11 | +0.0% | -26.3% | -33.9% | 0/6 |
| [[Volatility targeting agent\|Volatility targeting]] | Volatility | in | 0/0 | -2.2% | -36.7% | -40.3% | 1/6 |
| [[Low-volatility regime agent\|Low-volatility regime]] | Volatility | out | 2/5 | -2.9% | -38.1% | -41.1% | 1/6 |
| [[Fear & Greed contrarian agent\|Fear & Greed contrarian]] | New data | in | 0/0 | -1.9% | -43.6% | -45.6% | lost to Twin Trend |
| [[Turn of the month agent\|Turn of the month]] | Calendar | in | 5/11 | -2.7% | -46.9% | -49.0% | 4/6 |
| [[Exchange net flows agent\|Exchange net flows]] | On-chain | in | 0/0 | -2.7% | -49.5% | -51.3% | 1/6 |
| [[Day-of-week agent\|Day-of-week]] | Calendar | in | 20/51 | -2.7% | -52.4% | -53.2% | 0/6 |

"Last 365 days" replays each agent's exact rules over the past year with costs, so it means something from day one; "paper since start" is the live record. A year is short: don't crown a winner from this table alone ([[Lesson - Few independent cases]], [[Overfitting]]).

Website: https://michael6741.github.io/agents.html
