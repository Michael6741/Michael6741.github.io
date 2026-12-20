---
type: market
updated: 2026-12-20T08:34:37+00:00
---
# Prediction market

*Rewritten every hour by `bot/predict.py`: hand edits here are lost.*

A play-money market (P$, never real money) where every research agent turns what it holds into a forecast and bets on yes/no questions about prices and the economy. The price of YES is the crowd's chance. Questions resolve from real data; agents are scored on profit and Brier score (lower is better), against a Market baseline trader that has no opinion. Page: https://michael6741.github.io/predict.html

## What it's teaching us so far
- 1 of 32 agents with 5+ resolved questions forecast better than the baseline (their holdings carried real information about the next move).
- Best: [[BTC and ETH forecaster|BTC/ETH Forecaster]]: Brier 0.148 over 14 questions, +0.074 vs baseline.
- Best: [[Conviction sizing agent|Conviction sizing]]: Brier 0.226 over 14 questions, -0.003 vs baseline.
- Best: [[MVRV valuation bands agent|MVRV valuation bands]]: Brier 0.237 over 14 questions, -0.014 vs baseline.
- Worst: [[Multi-length trend vote agent|Multi-length trend vote]]: Brier 0.276, -0.053 vs baseline.
- Worst: [[Moving-average crossover agent|Moving-average crossover]]: Brier 0.267, -0.044 vs baseline.
- A few dozen questions is noise. Treat this as a clue for [[Ideas inbox|ideas]], never a reason to change [[Twin Trend]] (see [[How the bot learns]]).

## Open questions
| Question | Crowd chance of YES | Baseline at open | Resolves |
|---|---|---|---|
| Will Bitcoin close below $42,500 (about 8% down) on Tue Dec 22? | 10% | 25% | 2026-12-22 |
| Will the VIX fear gauge be above 21.5 on Tue Dec 15? | 47% | 51% | 2026-12-15 |
| Will the 10-year Treasury yield be above 5.01% on Tue Dec 22? | 50% | 50% | 2026-12-22 |
| Will the next unemployment rate be above 4.0%? | 25% | 33% | next report |
| Will SPY (the S&P 500) close above $688.57 on Tue Dec 22? | 96% | 50% | 2026-12-22 |
| Will QQQ (the Nasdaq 100) close above $626.53 on Tue Dec 22? | 97% | 50% | 2026-12-22 |
| Will Bitcoin close above $44,000 on Wed Dec 23? | 72% | 52% | 2026-12-23 |
| Will Ether close above $1,375 on Wed Dec 23? | 93% | 51% | 2026-12-23 |
| Will Bitcoin close above $47,000 on Mon Dec 21? (1-day, Kalshi-style) | 40% | 51% | 2026-12-21 |
| Will Ether close above $1,560 on Mon Dec 21? (1-day, Kalshi-style) | 46% | 52% | 2026-12-21 |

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
| Market baseline | P$1,423 | +423 | 16 | 0.218 |  |
| [[MACD agent|MACD]] | P$1,289 | +289 | 14 | 0.243 | -0.020 |
| [[BTC and ETH forecaster|BTC/ETH Forecaster]] | P$1,255 | +255 | 14 | 0.148 | +0.074 |
| [[All-weather mix (stock agent)|All-weather mix]] | P$1,231 | +231 | 2 | 0.124 | +0.062 |
| [[Two of three alarms (stock agent)|Two of three alarms]] | P$1,213 | +213 | 2 | 0.102 | +0.084 |
| [[S&P 500 trend switch (stock agent)|S&P 500 trend switch]] | P$1,198 | +198 | 2 | 0.102 | +0.084 |
| [[Team vote agent|Team vote]] | P$1,190 | +190 | 14 | 0.243 | -0.020 |
| [[MVRV valuation bands agent|MVRV valuation bands]] | P$1,162 | +162 | 14 | 0.237 | -0.014 |
| [[Active-address momentum agent|Active-address momentum]] | P$1,142 | +142 | 14 | 0.237 | -0.014 |
| [[Nasdaq trend switch (stock agent)|Nasdaq trend switch]] | P$1,142 | +142 | 2 | 0.102 | +0.084 |

## Every agent's record
Linked here so each agent's memory note shows it: [[MACD agent]] · [[BTC and ETH forecaster]] · [[All-weather mix (stock agent)]] · [[Two of three alarms (stock agent)]] · [[S&P 500 trend switch (stock agent)]] · [[Team vote agent]] · [[MVRV valuation bands agent]] · [[Active-address momentum agent]] · [[Nasdaq trend switch (stock agent)]] · [[Moving-average crossover agent]] · [[Dual momentum (stock agent)]] · [[Stock Twin Trend (stock agent)]] · [[Day-of-week agent]] · [[Exchange net flows agent]] · [[Fear & Greed contrarian agent]] · [[Conviction sizing agent]] · [[Adaptive moving average (KAMA) agent]] · [[Jobs + trend (stock agent)]] · [[Twin Trend, bigger risk budget agent]] · [[Market mood switch agent]] · [[Bollinger band reversion agent]] · [[S&P 500 buy and hold (stock agent)]] · [[Buy after deep crashes agent]] · [[Stablecoin liquidity trend agent]] · [[Dip buyer (stock agent)]] · [[Funding-rate guard agent]] · [[Twin Trend + halving filter agent]] · [[Volatility targeting agent]] · [[ETH-BTC rotation agent]] · [[Jobs + trend 1.5x (stock agent)]] · [[Hash-rate ribbon agent]] · [[S&P 500 + Bitcoin trend slice (stock agent)]] · [[Donchian breakout agent]] · [[Halving cycle agent]] · [[RSI dip-buying in uptrends agent]] · [[Calm Compounder (stock agent)]] · [[Majority vote agent]] · [[Steady momentum (stock agent)]] · [[Moving-average filter agent]] · [[Twin Trend + bubble brake agent]] · [[Momentum + calm blend (stock agent)]] · [[Time-series momentum agent]] · [[Sector rotation (stock agent)]] · [[Momentum leaders (stock agent)]] · [[Fear & Greed trend agent]] · [[Jobs + trend + crash brake (stock agent)]] · [[Multi-length trend vote agent]] · [[Equal-weight S&P 500 (stock agent)]] · [[Low-volatility regime agent]] · [[Turn of the month agent]]

## How it works
- Market maker: LMSR with liquidity 120; it opens each question at the baseline chance.
- Each trader starts with P$1,000, bets at most P$40 per question per new data point (less once it has lost money) and P$160 per question, and only when its chance differs from the price by 3+ points.
- An agent holding the asset leans its expected move up by 0.35 standard deviations; one in cash leans down. Stock agents lean by how much of their money is in stocks (and the opposite way on the VIX).
- The [[BTC and ETH forecaster]] doesn't lean on holdings: it prices BTC/ETH questions from hourly volatility (see [[Forecast lab (Dec 2026)]]) and may re-bet once per new hourly price. Everyone forecasts from the latest hourly price.
- Mikey's own bets live in his browser on the Predictions page, and never move these prices.

See also: [[Home]] · [[Agent leaderboard]] · [[Feed]]
