---
type: market
updated: 2026-12-15T23:35:52+00:00
---
# Prediction market

*Rewritten every hour by `bot/predict.py`: hand edits here are lost.*

A play-money market (P$, never real money) where every research agent turns what it holds into a forecast and bets on yes/no questions about prices and the economy. The price of YES is the crowd's chance. Questions resolve from real data; agents are scored on profit and Brier score (lower is better), against a Market baseline trader that has no opinion. Page: https://michael6741.github.io/predict.html

## What it's teaching us so far
- 1 of 32 agents with 5+ resolved questions forecast better than the baseline (their holdings carried real information about the next move).
- Best: [[BTC and ETH forecaster|BTC/ETH Forecaster]]: Brier 0.073 over 6 questions, +0.129 vs baseline.
- Best: [[Active-address momentum agent|Active-address momentum]]: Brier 0.217 over 6 questions, -0.015 vs baseline.
- Best: [[Fear & Greed contrarian agent|Fear & Greed contrarian]]: Brier 0.217 over 6 questions, -0.015 vs baseline.
- Worst: [[Moving-average crossover agent|Moving-average crossover]]: Brier 0.282, -0.080 vs baseline.
- Worst: [[Buy after deep crashes agent|Buy after deep crashes]]: Brier 0.282, -0.080 vs baseline.
- A few dozen questions is noise. Treat this as a clue for [[Ideas inbox|ideas]], never a reason to change [[Twin Trend]] (see [[How the bot learns]]).

## Open questions
| Question | Crowd chance of YES | Baseline at open | Resolves |
|---|---|---|---|
| Will Bitcoin close above $46,500 on Tue Dec 15? | 20% | 49% | 2026-12-15 |
| Will Bitcoin close below $42,500 (about 8% down) on Tue Dec 22? | 37% | 25% | 2026-12-22 |
| Will Ether close above $1,425 on Tue Dec 15? | 13% | 52% | 2026-12-15 |
| Will the VIX fear gauge be above 21.5 on Tue Dec 15? | 47% | 51% | 2026-12-15 |
| Will the 10-year Treasury yield be above 5.01% on Tue Dec 22? | 50% | 50% | 2026-12-22 |
| Will the next unemployment rate be above 4.0%? | 25% | 33% | next report |
| Will Bitcoin close above $47,500 on Tue Dec 15? (1-day, Kalshi-style) | 23% | 51% | 2026-12-15 |
| Will Ether close above $1,470 on Tue Dec 15? (1-day, Kalshi-style) | 5% | 49% | 2026-12-15 |
| Will SPY (the S&P 500) close above $688.57 on Tue Dec 22? | 64% | 50% | 2026-12-22 |
| Will QQQ (the Nasdaq 100) close above $626.53 on Tue Dec 22? | 64% | 50% | 2026-12-22 |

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

## Leaderboard (top 10 by money)
| Trader | Money | Profit | Resolved | Brier | vs baseline |
|---|---|---|---|---|---|
| [[Two of three alarms (stock agent)|Two of three alarms]] | P$1,285 | +285 | 2 | 0.102 | +0.084 |
| [[S&P 500 trend switch (stock agent)|S&P 500 trend switch]] | P$1,260 | +260 | 2 | 0.102 | +0.084 |
| [[All-weather mix (stock agent)|All-weather mix]] | P$1,256 | +256 | 2 | 0.124 | +0.062 |
| [[Nasdaq trend switch (stock agent)|Nasdaq trend switch]] | P$1,248 | +248 | 2 | 0.102 | +0.084 |
| [[Dual momentum (stock agent)|Dual momentum]] | P$1,214 | +214 | 2 | 0.102 | +0.084 |
| [[Stock Twin Trend (stock agent)|Stock Twin Trend]] | P$1,207 | +207 | 2 | 0.102 | +0.084 |
| [[Moving-average crossover agent|Moving-average crossover]] | P$1,171 | +171 | 6 | 0.282 | -0.080 |
| Market baseline | P$1,118 | +118 | 8 | 0.198 |  |
| [[BTC and ETH forecaster|BTC/ETH Forecaster]] | P$1,115 | +115 | 6 | 0.073 | +0.129 |
| [[Buy after deep crashes agent|Buy after deep crashes]] | P$1,110 | +110 | 6 | 0.282 | -0.080 |

## Every agent's record
Linked here so each agent's memory note shows it: [[Two of three alarms (stock agent)]] · [[S&P 500 trend switch (stock agent)]] · [[All-weather mix (stock agent)]] · [[Nasdaq trend switch (stock agent)]] · [[Dual momentum (stock agent)]] · [[Stock Twin Trend (stock agent)]] · [[Moving-average crossover agent]] · [[BTC and ETH forecaster]] · [[Buy after deep crashes agent]] · [[MACD agent]] · [[Moving-average filter agent]] · [[Funding-rate guard agent]] · [[ETH-BTC rotation agent]] · [[Twin Trend, bigger risk budget agent]] · [[Hash-rate ribbon agent]] · [[Fear & Greed trend agent]] · [[Team vote agent]] · [[Halving cycle agent]] · [[Twin Trend + bubble brake agent]] · [[Stablecoin liquidity trend agent]] · [[Active-address momentum agent]] · [[Adaptive moving average (KAMA) agent]] · [[Donchian breakout agent]] · [[Day-of-week agent]] · [[Fear & Greed contrarian agent]] · [[RSI dip-buying in uptrends agent]] · [[Majority vote agent]] · [[Jobs + trend (stock agent)]] · [[Multi-length trend vote agent]] · [[Time-series momentum agent]] · [[MVRV valuation bands agent]] · [[Twin Trend + halving filter agent]] · [[Exchange net flows agent]] · [[Volatility targeting agent]] · [[S&P 500 buy and hold (stock agent)]] · [[Jobs + trend 1.5x (stock agent)]] · [[Market mood switch agent]] · [[Bollinger band reversion agent]] · [[Low-volatility regime agent]] · [[S&P 500 + Bitcoin trend slice (stock agent)]] · [[Turn of the month agent]] · [[Dip buyer (stock agent)]] · [[Calm Compounder (stock agent)]] · [[Sector rotation (stock agent)]] · [[Momentum + calm blend (stock agent)]] · [[Steady momentum (stock agent)]] · [[Jobs + trend + crash brake (stock agent)]] · [[Momentum leaders (stock agent)]] · [[Equal-weight S&P 500 (stock agent)]] · [[Conviction sizing agent]]

## How it works
- Market maker: LMSR with liquidity 120; it opens each question at the baseline chance.
- Each trader starts with P$1,000, bets at most P$40 per question per new data point (less once it has lost money) and P$160 per question, and only when its chance differs from the price by 3+ points.
- An agent holding the asset leans its expected move up by 0.35 standard deviations; one in cash leans down. Stock agents lean by how much of their money is in stocks (and the opposite way on the VIX).
- The [[BTC and ETH forecaster]] doesn't lean on holdings: it prices BTC/ETH questions from hourly volatility (see [[Forecast lab (Dec 2026)]]) and may re-bet once per new hourly price. Everyone forecasts from the latest hourly price.
- Mikey's own bets live in his browser on the Predictions page, and never move these prices.

See also: [[Home]] · [[Agent leaderboard]] · [[Feed]]
