---
type: database
tags: [database, agent]
---
# Smarter agents

Every agent got a self-tuning twin. Each January it looks back over **all earlier trades in the [[Trade database]]** and switches to whichever setting and add-on did best (by [[Sharpe ratio]]). It never sees the future, so this is a fair [[Walk-forward test]].

An upgrade was kept only if, from 2019 on, the self-tuning version beat the original on Sharpe by at least 0.10, its worst drop was no more than 5 points deeper, and it still won with triple costs and with trades a day late ([[Stress test]]).

**Result: 3 of 20 agents got smarter:** [[Moving-average filter agent|Moving-average filter]], [[Buy after deep crashes agent|Buy after deep crashes]], [[ETH-BTC rotation agent|ETH-BTC rotation]]. The rest keep their original settings.

| Agent | Original (2019 on: return/yr · Sharpe · worst drop) | Self-tuning | Verdict |
|---|---|---|---|
| [[Moving-average filter agent\|Moving-average filter]] | +27% · 0.79 · -65% | +39% · 1.24 · -41% | **upgraded** |
| [[Moving-average crossover agent\|Moving-average crossover]] | +45% · 1.08 · -55% | +17% · 0.68 · -67% | kept original |
| [[Donchian breakout agent\|Donchian breakout]] | +32% · 0.92 · -58% | +23% · 1.05 · -37% | kept original |
| [[Time-series momentum agent\|Time-series momentum]] | +52% · 1.21 · -50% | +30% · 1.02 · -50% | kept original |
| [[Multi-length trend vote agent\|Multi-length trend vote]] | +37% · 0.99 · -61% | +28% · 1.03 · -48% | kept original |
| [[MACD agent\|MACD]] | +35% · 0.93 · -53% | +19% · 0.93 · -30% | kept original |
| [[Adaptive moving average (KAMA) agent\|Adaptive moving average (KAMA)]] | +28% · 0.82 · -63% | +24% · 0.87 · -49% | kept original |
| [[RSI dip-buying in uptrends agent\|RSI dip-buying in uptrends]] | -4% · -0.13 · -58% | -7% · -0.44 · -53% | kept original |
| [[Bollinger band reversion agent\|Bollinger band reversion]] | +4% · 0.30 · -46% | +3% · 0.26 · -31% | kept original |
| [[Buy after deep crashes agent\|Buy after deep crashes]] | +37% · 0.84 · -77% | +31% · 1.04 · -45% | **upgraded** |
| [[Volatility targeting agent\|Volatility targeting]] | +25% · 0.83 · -52% | +14% · 0.86 · -25% | kept original |
| [[Low-volatility regime agent\|Low-volatility regime]] | +27% · 0.74 · -75% | +24% · 0.87 · -48% | kept original |
| [[Day-of-week agent\|Day-of-week]] | +19% · 0.59 · -82% | +12% · 0.52 · -50% | kept original |
| [[Halving cycle agent\|Halving cycle]] | +49% · 1.10 · -61% | +15% · 0.66 · -46% | kept original |
| [[Turn of the month agent\|Turn of the month]] | +33% · 0.83 · -56% | +6% · 0.34 · -59% | kept original |
| [[MVRV valuation bands agent\|MVRV valuation bands]] | +61% · 1.18 · -61% | +18% · 0.62 · -74% | kept original |
| [[Active-address momentum agent\|Active-address momentum]] | +37% · 0.90 · -66% | +20% · 0.84 · -34% | kept original |
| [[Hash-rate ribbon agent\|Hash-rate ribbon]] | +44% · 0.94 · -79% | +17% · 0.59 · -77% | kept original |
| [[Exchange net flows agent\|Exchange net flows]] | +27% · 0.82 · -65% | +19% · 0.79 · -53% | kept original |
| [[ETH-BTC rotation agent\|ETH-BTC rotation]] | +40% · 0.84 · -73% | +36% · 1.12 · -35% | **upgraded** |
| [[Twin Trend]] (the bot) | +44% · 1.41 · -37% | | stays the bot |
| [[Holding (benchmark)\|Holding BTC]] | +42% · 0.88 · -77% | | |

## What it learned
- Volatility sizing (alone or with the 200-day filter) was the add-on picked in 87% of agent-years. Sizing positions to volatility ([[Volatility targeting]]) helped almost every agent cut its worst drop; it's already built into [[Twin Trend]]. See [[Lesson - Volatility sizing was the most useful add-on]].
- Re-tuning every year usually did **not** beat the settings the original research picked: in this test, last period's best setting was often about to stop working. [[Lesson - Self-tuning rarely beats good fixed settings]].
- No agent, original or self-tuning, beat [[Twin Trend]] on Sharpe and worst drop, so the bot is unchanged ([[How the bot learns]]).

Full numbers: `results/agent_upgrades.json`. Rebuilt by `python3 bot/tradedb.py`.
