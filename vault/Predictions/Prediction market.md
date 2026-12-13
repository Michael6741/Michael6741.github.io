---
type: market
updated: 2026-12-13T15:33:45+00:00
---
# Prediction market

*Rewritten every hour by `bot/predict.py`: hand edits here are lost.*

A play-money market (P$, never real money) where every research agent turns what it holds into a forecast and bets on yes/no questions about prices and the economy. The price of YES is the crowd's chance. Questions resolve from real data; agents are scored on profit and Brier score (lower is better), against a Market baseline trader that has no opinion. Page: https://michael6741.github.io/predict.html

## What it's teaching us so far
- Too early: an agent needs at least 5 resolved questions before its record means anything.

## Open questions
| Question | Crowd chance of YES | Baseline at open | Resolves |
|---|---|---|---|
| Will Bitcoin close above $46,500 on Tue Dec 15? | 52% | 49% | 2026-12-15 |
| Will Bitcoin close below $42,500 (about 8% down) on Tue Dec 22? | 25% | 25% | 2026-12-22 |
| Will Ether close above $1,425 on Tue Dec 15? | 51% | 52% | 2026-12-15 |
| Will SPY (the S&P 500) close above $721.14 on Tue Dec 15? | 20% | 50% | 2026-12-15 |
| Will QQQ (the Nasdaq 100) close above $644.16 on Tue Dec 15? | 35% | 50% | 2026-12-15 |
| Will the VIX fear gauge be above 21.5 on Tue Dec 15? | 47% | 51% | 2026-12-15 |
| Will the 10-year Treasury yield be above 5.01% on Tue Dec 22? | 50% | 50% | 2026-12-22 |
| Will the next unemployment rate be above 4.0%? | 25% | 33% | next report |
| Will Bitcoin close above $47,000 on Sun Dec 13? (1-day, Kalshi-style) | 51% | 47% | 2026-12-13 |
| Will Ether close above $1,450 on Sun Dec 13? (1-day, Kalshi-style) | 44% | 47% | 2026-12-13 |

## Recently resolved
| Question | Answer | Final crowd chance | Actual |
|---|---|---|---|
| Will Ether close above $1,430 on Wed Dec 9? (1-day, Kalshi-style) | YES | 55% | 1,510.08 on 2026-12-09 |
| Will Bitcoin close above $47,500 on Wed Dec 9? (1-day, Kalshi-style) | YES | 56% | 50,438.99 on 2026-12-09 |
| Will Ether close above $1,510 on Fri Dec 11? (1-day, Kalshi-style) | NO | 8% | 1,449.03 on 2026-12-11 |
| Will Bitcoin close above $50,500 on Fri Dec 11? (1-day, Kalshi-style) | NO | 3% | 46,934.52 on 2026-12-11 |

## Leaderboard (top 10 by money)
| Trader | Money | Profit | Resolved | Brier | vs baseline |
|---|---|---|---|---|---|
| [[BTC and ETH forecaster|BTC/ETH Forecaster]] | P$1,161 | +161 | 4 | 0.068 | +0.125 |
| Market baseline | P$1,147 | +147 | 4 | 0.193 |  |
| [[Two of three alarms (stock agent)|Two of three alarms]] | P$1,122 | +122 | 0 |  |  |
| [[All-weather mix (stock agent)|All-weather mix]] | P$1,113 | +113 | 0 |  |  |
| [[S&P 500 trend switch (stock agent)|S&P 500 trend switch]] | P$1,107 | +107 | 0 |  |  |
| [[Nasdaq trend switch (stock agent)|Nasdaq trend switch]] | P$1,107 | +107 | 0 |  |  |
| [[Stock Twin Trend (stock agent)|Stock Twin Trend]] | P$1,085 | +85 | 0 |  |  |
| [[Dual momentum (stock agent)|Dual momentum]] | P$1,080 | +80 | 0 |  |  |
| [[Active-address momentum agent|Active-address momentum]] | P$1,076 | +76 | 4 | 0.203 | -0.010 |
| [[Twin Trend, bigger risk budget agent|Twin Trend, bigger risk budget]] | P$1,064 | +64 | 4 | 0.240 | -0.048 |

## Every agent's record
Linked here so each agent's memory note shows it: [[BTC and ETH forecaster]] · [[Two of three alarms (stock agent)]] · [[All-weather mix (stock agent)]] · [[S&P 500 trend switch (stock agent)]] · [[Nasdaq trend switch (stock agent)]] · [[Stock Twin Trend (stock agent)]] · [[Dual momentum (stock agent)]] · [[Active-address momentum agent]] · [[Twin Trend, bigger risk budget agent]] · [[Stablecoin liquidity trend agent]] · [[Moving-average crossover agent]] · [[Exchange net flows agent]] · [[Day-of-week agent]] · [[MVRV valuation bands agent]] · [[Fear & Greed trend agent]] · [[Fear & Greed contrarian agent]] · [[Halving cycle agent]] · [[Moving-average filter agent]] · [[MACD agent]] · [[Buy after deep crashes agent]] · [[Turn of the month agent]] · [[Volatility targeting agent]] · [[Jobs + trend (stock agent)]] · [[Time-series momentum agent]] · [[Bollinger band reversion agent]] · [[ETH-BTC rotation agent]] · [[Hash-rate ribbon agent]] · [[Majority vote agent]] · [[Jobs + trend 1.5x (stock agent)]] · [[Adaptive moving average (KAMA) agent]] · [[Team vote agent]] · [[RSI dip-buying in uptrends agent]] · [[S&P 500 buy and hold (stock agent)]] · [[Twin Trend + bubble brake agent]] · [[Sector rotation (stock agent)]] · [[Multi-length trend vote agent]] · [[S&P 500 + Bitcoin trend slice (stock agent)]] · [[Funding-rate guard agent]] · [[Donchian breakout agent]] · [[Twin Trend + halving filter agent]] · [[Jobs + trend + crash brake (stock agent)]] · [[Equal-weight S&P 500 (stock agent)]] · [[Dip buyer (stock agent)]] · [[Momentum + calm blend (stock agent)]] · [[Steady momentum (stock agent)]] · [[Calm Compounder (stock agent)]] · [[Low-volatility regime agent]] · [[Market mood switch agent]] · [[Momentum leaders (stock agent)]] · [[Conviction sizing agent]]

## How it works
- Market maker: LMSR with liquidity 120; it opens each question at the baseline chance.
- Each trader starts with P$1,000, bets at most P$40 per question per new data point (less once it has lost money) and P$160 per question, and only when its chance differs from the price by 3+ points.
- An agent holding the asset leans its expected move up by 0.35 standard deviations; one in cash leans down. Stock agents lean by how much of their money is in stocks (and the opposite way on the VIX).
- The [[BTC and ETH forecaster]] doesn't lean on holdings: it prices BTC/ETH questions from hourly volatility (see [[Forecast lab (Dec 2026)]]) and may re-bet once per new hourly price. Everyone forecasts from the latest hourly price.
- Mikey's own bets live in his browser on the Predictions page, and never move these prices.

See also: [[Home]] · [[Agent leaderboard]] · [[Feed]]
