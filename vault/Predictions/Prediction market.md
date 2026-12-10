---
type: market
updated: 2026-12-10T05:33:38+00:00
---
# Prediction market

*Rewritten every hour by `bot/predict.py`: hand edits here are lost.*

A play-money market (P$, never real money) where every research agent turns what it holds into a forecast and bets on yes/no questions about prices and the economy. The price of YES is the crowd's chance. Questions resolve from real data; agents are scored on profit and Brier score (lower is better), against a Market baseline trader that has no opinion. Page: https://michael6741.github.io/predict.html

## What it's teaching us so far
- Too early: an agent needs at least 5 resolved questions before its record means anything.

## Open questions
| Question | Crowd chance of YES | Baseline at open | Resolves |
|---|---|---|---|
| Will Bitcoin close above $46,500 on Tue Dec 15? | 80% | 49% | 2026-12-15 |
| Will Bitcoin close below $42,500 (about 8% down) on Tue Dec 22? | 11% | 25% | 2026-12-22 |
| Will Ether close above $1,425 on Tue Dec 15? | 63% | 52% | 2026-12-15 |
| Will SPY (the S&P 500) close above $721.14 on Tue Dec 15? | 71% | 50% | 2026-12-15 |
| Will QQQ (the Nasdaq 100) close above $644.16 on Tue Dec 15? | 50% | 50% | 2026-12-15 |
| Will the VIX fear gauge be above 21.5 on Tue Dec 15? | 47% | 51% | 2026-12-15 |
| Will the 10-year Treasury yield be above 5.01% on Tue Dec 22? | 50% | 50% | 2026-12-22 |
| Will the next unemployment rate be above 4.0%? | 25% | 33% | next report |
| Will Bitcoin close above $50,500 on Fri Dec 11? (1-day, Kalshi-style) | 29% | 49% | 2026-12-11 |
| Will Ether close above $1,510 on Fri Dec 11? (1-day, Kalshi-style) | 36% | 50% | 2026-12-11 |

## Recently resolved
| Question | Answer | Final crowd chance | Actual |
|---|---|---|---|
| Will Ether close above $1,430 on Wed Dec 9? (1-day, Kalshi-style) | YES | 55% | 1,510.08 on 2026-12-09 |
| Will Bitcoin close above $47,500 on Wed Dec 9? (1-day, Kalshi-style) | YES | 56% | 50,438.99 on 2026-12-09 |

## Leaderboard (top 10 by money)
| Trader | Money | Profit | Resolved | Brier | vs baseline |
|---|---|---|---|---|---|
| [[BTC and ETH forecaster|BTC/ETH Forecaster]] | P$1,297 | +297 | 2 | 0.097 | +0.162 |
| Market baseline | P$1,173 | +173 | 2 | 0.259 |  |
| [[Exchange net flows agent|Exchange net flows]] | P$1,167 | +167 | 2 | 0.273 | -0.014 |
| [[Day-of-week agent|Day-of-week]] | P$1,158 | +158 | 2 | 0.273 | -0.014 |
| [[Active-address momentum agent|Active-address momentum]] | P$1,157 | +157 | 2 | 0.273 | -0.014 |
| [[MVRV valuation bands agent|MVRV valuation bands]] | P$1,154 | +154 | 2 | 0.273 | -0.014 |
| [[Turn of the month agent|Turn of the month]] | P$1,135 | +135 | 2 | 0.273 | -0.014 |
| [[Fear & Greed contrarian agent|Fear & Greed contrarian]] | P$1,126 | +126 | 2 | 0.273 | -0.014 |
| [[Volatility targeting agent|Volatility targeting]] | P$1,115 | +115 | 2 | 0.273 | -0.014 |
| [[Bollinger band reversion agent|Bollinger band reversion]] | P$1,083 | +83 | 2 | 0.273 | -0.014 |

## Every agent's record
Linked here so each agent's memory note shows it: [[BTC and ETH forecaster]] · [[Exchange net flows agent]] · [[Day-of-week agent]] · [[Active-address momentum agent]] · [[MVRV valuation bands agent]] · [[Turn of the month agent]] · [[Fear & Greed contrarian agent]] · [[Volatility targeting agent]] · [[Bollinger band reversion agent]] · [[Steady momentum (stock agent)]] · [[Jobs + trend 1.5x (stock agent)]] · [[S&P 500 + Bitcoin trend slice (stock agent)]] · [[Sector rotation (stock agent)]] · [[Momentum + calm blend (stock agent)]] · [[Momentum leaders (stock agent)]] · [[Calm Compounder (stock agent)]] · [[Jobs + trend (stock agent)]] · [[All-weather mix (stock agent)]] · [[Dip buyer (stock agent)]] · [[Jobs + trend + crash brake (stock agent)]] · [[Twin Trend, bigger risk budget agent]] · [[Fear & Greed trend agent]] · [[S&P 500 buy and hold (stock agent)]] · [[Equal-weight S&P 500 (stock agent)]] · [[Moving-average crossover agent]] · [[Halving cycle agent]] · [[Stablecoin liquidity trend agent]] · [[Stock Twin Trend (stock agent)]] · [[Dual momentum (stock agent)]] · [[Buy after deep crashes agent]] · [[Two of three alarms (stock agent)]] · [[Nasdaq trend switch (stock agent)]] · [[S&P 500 trend switch (stock agent)]] · [[Time-series momentum agent]] · [[Majority vote agent]] · [[Moving-average filter agent]] · [[Twin Trend + halving filter agent]] · [[RSI dip-buying in uptrends agent]] · [[Hash-rate ribbon agent]] · [[ETH-BTC rotation agent]] · [[Multi-length trend vote agent]] · [[Team vote agent]] · [[Conviction sizing agent]] · [[MACD agent]] · [[Low-volatility regime agent]] · [[Twin Trend + bubble brake agent]] · [[Donchian breakout agent]] · [[Market mood switch agent]] · [[Adaptive moving average (KAMA) agent]] · [[Funding-rate guard agent]]

## How it works
- Market maker: LMSR with liquidity 120; it opens each question at the baseline chance.
- Each trader starts with P$1,000, bets at most P$40 per question per new data point (less once it has lost money) and P$160 per question, and only when its chance differs from the price by 3+ points.
- An agent holding the asset leans its expected move up by 0.35 standard deviations; one in cash leans down. Stock agents lean by how much of their money is in stocks (and the opposite way on the VIX).
- The [[BTC and ETH forecaster]] doesn't lean on holdings: it prices BTC/ETH questions from hourly volatility (see [[Forecast lab (Dec 2026)]]) and may re-bet once per new hourly price. Everyone forecasts from the latest hourly price.
- Mikey's own bets live in his browser on the Predictions page, and never move these prices.

See also: [[Home]] · [[Agent leaderboard]] · [[Feed]]
