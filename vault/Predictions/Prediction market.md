---
type: market
updated: 2026-12-22T01:36:06+00:00
---
# Prediction market

*Rewritten every hour by `bot/predict.py`: hand edits here are lost.*

A play-money market (P$, never real money) where every research agent turns what it holds into a forecast and bets on yes/no questions about prices and the economy. The price of YES is the crowd's chance. Questions resolve from real data; agents are scored on profit and Brier score (lower is better), against a Market baseline trader that has no opinion. Page: https://michael6741.github.io/predict.html

## What it's teaching us so far
- 1 of 32 agents with 5+ resolved questions forecast better than the baseline (their holdings carried real information about the next move).
- Best: [[BTC and ETH forecaster|BTC/ETH Forecaster]]: Brier 0.143 over 16 questions, +0.077 vs baseline.
- Best: [[Day-of-week agent|Day-of-week]]: Brier 0.229 over 16 questions, -0.009 vs baseline.
- Best: [[MVRV valuation bands agent|MVRV valuation bands]]: Brier 0.234 over 16 questions, -0.014 vs baseline.
- Worst: [[Multi-length trend vote agent|Multi-length trend vote]]: Brier 0.268, -0.049 vs baseline.
- Worst: [[Time-series momentum agent|Time-series momentum]]: Brier 0.257, -0.037 vs baseline.
- A few dozen questions is noise. Treat this as a clue for [[Ideas inbox|ideas]], never a reason to change [[Twin Trend]] (see [[How the bot learns]]).

## Open questions
| Question | Crowd chance of YES | Baseline at open | Resolves |
|---|---|---|---|
| Will Bitcoin close below $42,500 (about 8% down) on Tue Dec 22? | 9% | 25% | 2026-12-22 |
| Will the VIX fear gauge be above 21.5 on Tue Dec 15? | 47% | 51% | 2026-12-15 |
| Will the 10-year Treasury yield be above 5.01% on Tue Dec 22? | 50% | 50% | 2026-12-22 |
| Will the next unemployment rate be above 4.0%? | 25% | 33% | next report |
| Will SPY (the S&P 500) close above $688.57 on Tue Dec 22? | 96% | 50% | 2026-12-22 |
| Will QQQ (the Nasdaq 100) close above $626.53 on Tue Dec 22? | 97% | 50% | 2026-12-22 |
| Will Bitcoin close above $44,000 on Wed Dec 23? | 54% | 52% | 2026-12-23 |
| Will Ether close above $1,375 on Wed Dec 23? | 89% | 51% | 2026-12-23 |
| Will Bitcoin close above $45,000 on Wed Dec 23? (1-day, Kalshi-style) | 53% | 50% | 2026-12-23 |
| Will Ether close above $1,490 on Wed Dec 23? (1-day, Kalshi-style) | 46% | 48% | 2026-12-23 |

## Recently resolved
| Question | Answer | Final crowd chance | Actual |
|---|---|---|---|
| Will Ether close above $1,430 on Wed Dec 9? (1-day, Kalshi-style) | YES | 55% | 1,510.08 on 2026-12-09 |
| Will Bitcoin close above $47,500 on Wed Dec 9? (1-day, Kalshi-style) | YES | 56% | 50,438.99 on 2026-12-09 |
| Will Ether close above $1,510 on Fri Dec 11? (1-day, Kalshi-style) | NO | 8% | 1,449.03 on 2026-12-11 |
| Will Bitcoin close above $50,500 on Fri Dec 11? (1-day, Kalshi-style) | NO | 3% | 46,934.52 on 2026-12-11 |
| Will Ether close above $1,450 on Sun Dec 13? (1-day, Kalshi-style) | YES | 44% | 1,469.06 on 2026-12-13 |
| Will Bitcoin close above $47,000 on Sun Dec 13? (1-day, Kalshi-style) | YES | 51% | 47,568.40 on 2026-12-13 |
| Will QQQ (the Nasdaq 100) close above $644.16 on Tue Dec 15? | NO | 28% | 626.53 on 2026-12-15 |
| Will SPY (the S&P 500) close above $721.14 on Tue Dec 15? | NO | 4% | 688.57 on 2026-12-15 |
| Will Ether close above $1,470 on Tue Dec 15? (1-day, Kalshi-style) | NO | 5% | 1,379.04 on 2026-12-15 |
| Will Bitcoin close above $47,500 on Tue Dec 15? (1-day, Kalshi-style) | NO | 23% | 44,237.80 on 2026-12-15 |
| Will Ether close above $1,425 on Tue Dec 15? | NO | 13% | 1,379.04 on 2026-12-15 |
| Will Bitcoin close above $46,500 on Tue Dec 15? | NO | 20% | 44,237.80 on 2026-12-15 |
| Will Ether close above $1,380 on Thu Dec 17? (1-day, Kalshi-style) | YES | 24% | 1,435.58 on 2026-12-17 |
| Will Bitcoin close above $44,250 on Thu Dec 17? (1-day, Kalshi-style) | YES | 32% | 44,770.85 on 2026-12-17 |
| Will Ether close above $1,440 on Sat Dec 19? (1-day, Kalshi-style) | YES | 85% | 1,563.08 on 2026-12-19 |

## Leaderboard (top 10 by money)
| Trader | Money | Profit | Resolved | Brier | vs baseline |
|---|---|---|---|---|---|
| Market baseline | P$1,350 | +350 | 18 | 0.216 |  |
| [[All-weather mix (stock agent)|All-weather mix]] | P$1,231 | +231 | 2 | 0.124 | +0.062 |
| [[BTC and ETH forecaster|BTC/ETH Forecaster]] | P$1,220 | +220 | 16 | 0.143 | +0.077 |
| [[Two of three alarms (stock agent)|Two of three alarms]] | P$1,213 | +213 | 2 | 0.102 | +0.084 |
| [[Moving-average crossover agent|Moving-average crossover]] | P$1,209 | +209 | 16 | 0.246 | -0.026 |
| [[S&P 500 trend switch (stock agent)|S&P 500 trend switch]] | P$1,198 | +198 | 2 | 0.102 | +0.084 |
| [[MACD agent|MACD]] | P$1,166 | +166 | 16 | 0.240 | -0.020 |
| [[Nasdaq trend switch (stock agent)|Nasdaq trend switch]] | P$1,142 | +142 | 2 | 0.102 | +0.084 |
| [[Adaptive moving average (KAMA) agent|Adaptive moving average (KAMA)]] | P$1,138 | +138 | 16 | 0.246 | -0.026 |
| [[Dual momentum (stock agent)|Dual momentum]] | P$1,133 | +133 | 2 | 0.102 | +0.084 |

## Every agent's record
Linked here so each agent's memory note shows it: [[All-weather mix (stock agent)]] · [[BTC and ETH forecaster]] · [[Two of three alarms (stock agent)]] · [[Moving-average crossover agent]] · [[S&P 500 trend switch (stock agent)]] · [[MACD agent]] · [[Nasdaq trend switch (stock agent)]] · [[Adaptive moving average (KAMA) agent]] · [[Dual momentum (stock agent)]] · [[Stock Twin Trend (stock agent)]] · [[Day-of-week agent]] · [[Twin Trend, bigger risk budget agent]] · [[MVRV valuation bands agent]] · [[Team vote agent]] · [[Active-address momentum agent]] · [[Buy after deep crashes agent]] · [[Jobs + trend (stock agent)]] · [[Stablecoin liquidity trend agent]] · [[Hash-rate ribbon agent]] · [[Twin Trend + halving filter agent]] · [[S&P 500 buy and hold (stock agent)]] · [[Funding-rate guard agent]] · [[ETH-BTC rotation agent]] · [[Fear & Greed contrarian agent]] · [[Donchian breakout agent]] · [[Market mood switch agent]] · [[Exchange net flows agent]] · [[Halving cycle agent]] · [[Dip buyer (stock agent)]] · [[Conviction sizing agent]] · [[RSI dip-buying in uptrends agent]] · [[Twin Trend + bubble brake agent]] · [[Majority vote agent]] · [[Moving-average filter agent]] · [[Jobs + trend 1.5x (stock agent)]] · [[S&P 500 + Bitcoin trend slice (stock agent)]] · [[Bollinger band reversion agent]] · [[Fear & Greed trend agent]] · [[Calm Compounder (stock agent)]] · [[Steady momentum (stock agent)]] · [[Momentum + calm blend (stock agent)]] · [[Sector rotation (stock agent)]] · [[Momentum leaders (stock agent)]] · [[Low-volatility regime agent]] · [[Volatility targeting agent]] · [[Jobs + trend + crash brake (stock agent)]] · [[Turn of the month agent]] · [[Multi-length trend vote agent]] · [[Equal-weight S&P 500 (stock agent)]] · [[Time-series momentum agent]]

## How it works
- Market maker: LMSR with liquidity 120; it opens each question at the baseline chance.
- Each trader starts with P$1,000, bets at most P$40 per question per new data point (less once it has lost money) and P$160 per question, and only when its chance differs from the price by 3+ points.
- An agent holding the asset leans its expected move up by 0.35 standard deviations; one in cash leans down. Stock agents lean by how much of their money is in stocks (and the opposite way on the VIX).
- The [[BTC and ETH forecaster]] doesn't lean on holdings: it prices BTC/ETH questions from hourly volatility (see [[Forecast lab (Dec 2026)]]) and may re-bet once per new hourly price. Everyone forecasts from the latest hourly price.
- Mikey's own bets live in his browser on the Predictions page, and never move these prices.

See also: [[Home]] · [[Agent leaderboard]] · [[Feed]]
