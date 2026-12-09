---
type: market
updated: 2026-12-09T01:34:47+00:00
---
# Prediction market

*Rewritten every hour by `bot/predict.py`: hand edits here are lost.*

A play-money market (P$, never real money) where every research agent turns what it holds into a forecast and bets on yes/no questions about prices and the economy. The price of YES is the crowd's chance. Questions resolve from real data; agents are scored on profit and Brier score (lower is better), against a Market baseline trader that has no opinion. Page: https://michael6741.github.io/predict.html

## What it's teaching us so far
- Too early: an agent needs at least 5 resolved questions before its record means anything.

## Open questions
| Question | Crowd chance of YES | Baseline at open | Resolves |
|---|---|---|---|
| Will Bitcoin close above $46,500 on Tue Dec 15? | 68% | 49% | 2026-12-15 |
| Will Bitcoin close below $42,500 (about 8% down) on Tue Dec 22? | 17% | 25% | 2026-12-22 |
| Will Ether close above $1,425 on Tue Dec 15? | 57% | 52% | 2026-12-15 |
| Will SPY (the S&P 500) close above $721.14 on Tue Dec 15? | 69% | 50% | 2026-12-15 |
| Will QQQ (the Nasdaq 100) close above $644.16 on Tue Dec 15? | 46% | 50% | 2026-12-15 |
| Will the VIX fear gauge be above 21.5 on Tue Dec 15? | 54% | 51% | 2026-12-15 |
| Will the 10-year Treasury yield be above 5.01% on Tue Dec 22? | 50% | 50% | 2026-12-22 |
| Will the next unemployment rate be above 4.0%? | 25% | 33% | next report |
| Will Bitcoin close above $47,500 on Wed Dec 9? (1-day, Kalshi-style) | 48% | 51% | 2026-12-09 |
| Will Ether close above $1,430 on Wed Dec 9? (1-day, Kalshi-style) | 50% | 53% | 2026-12-09 |

## Recently resolved
| Question | Answer | Final crowd chance | Actual |
|---|---|---|---|
| (none yet) | | | |

## Leaderboard (top 10 by money)
| Trader | Money | Profit | Resolved | Brier | vs baseline |
|---|---|---|---|---|---|
| [[Exchange net flows agent|Exchange net flows]] | P$1,048 | +48 | 0 |  |  |
| [[MVRV valuation bands agent|MVRV valuation bands]] | P$1,043 | +43 | 0 |  |  |
| [[Turn of the month agent|Turn of the month]] | P$1,041 | +41 | 0 |  |  |
| [[Volatility targeting agent|Volatility targeting]] | P$1,040 | +40 | 0 |  |  |
| Market baseline | P$1,039 | +39 | 0 |  |  |
| [[Day-of-week agent|Day-of-week]] | P$1,037 | +37 | 0 |  |  |
| [[Active-address momentum agent|Active-address momentum]] | P$1,035 | +35 | 0 |  |  |
| [[BTC and ETH forecaster|BTC/ETH Forecaster]] | P$1,027 | +27 | 0 |  |  |
| [[S&P 500 + Bitcoin trend slice (stock agent)|S&P 500 + Bitcoin trend slice]] | P$1,027 | +27 | 0 |  |  |
| [[Steady momentum (stock agent)|Steady momentum]] | P$1,022 | +22 | 0 |  |  |

## Every agent's record
Linked here so each agent's memory note shows it: [[Exchange net flows agent]] · [[MVRV valuation bands agent]] · [[Turn of the month agent]] · [[Volatility targeting agent]] · [[Day-of-week agent]] · [[Active-address momentum agent]] · [[BTC and ETH forecaster]] · [[S&P 500 + Bitcoin trend slice (stock agent)]] · [[Steady momentum (stock agent)]] · [[Fear & Greed contrarian agent]] · [[Jobs + trend 1.5x (stock agent)]] · [[Bollinger band reversion agent]] · [[Calm Compounder (stock agent)]] · [[Multi-length trend vote agent]] · [[Dip buyer (stock agent)]] · [[Jobs + trend + crash brake (stock agent)]] · [[Momentum leaders (stock agent)]] · [[Jobs + trend (stock agent)]] · [[Twin Trend, bigger risk budget agent]] · [[Fear & Greed trend agent]] · [[Time-series momentum agent]] · [[Moving-average crossover agent]] · [[Low-volatility regime agent]] · [[All-weather mix (stock agent)]] · [[Twin Trend + halving filter agent]] · [[RSI dip-buying in uptrends agent]] · [[Momentum + calm blend (stock agent)]] · [[Moving-average filter agent]] · [[S&P 500 buy and hold (stock agent)]] · [[Two of three alarms (stock agent)]] · [[Equal-weight S&P 500 (stock agent)]] · [[Nasdaq trend switch (stock agent)]] · [[Donchian breakout agent]] · [[Dual momentum (stock agent)]] · [[Stock Twin Trend (stock agent)]] · [[Buy after deep crashes agent]] · [[Majority vote agent]] · [[Sector rotation (stock agent)]] · [[Hash-rate ribbon agent]] · [[Stablecoin liquidity trend agent]] · [[Adaptive moving average (KAMA) agent]] · [[Team vote agent]] · [[S&P 500 trend switch (stock agent)]] · [[Halving cycle agent]] · [[Market mood switch agent]] · [[ETH-BTC rotation agent]] · [[Twin Trend + bubble brake agent]] · [[Funding-rate guard agent]] · [[MACD agent]] · [[Conviction sizing agent]]

## How it works
- Market maker: LMSR with liquidity 120; it opens each question at the baseline chance.
- Each trader starts with P$1,000, bets at most P$40 per question per new data point (less once it has lost money) and P$160 per question, and only when its chance differs from the price by 3+ points.
- An agent holding the asset leans its expected move up by 0.35 standard deviations; one in cash leans down. Stock agents lean by how much of their money is in stocks (and the opposite way on the VIX).
- The [[BTC and ETH forecaster]] doesn't lean on holdings: it prices BTC/ETH questions from hourly volatility (see [[Forecast lab (Dec 2026)]]) and may re-bet once per new hourly price. Everyone forecasts from the latest hourly price.
- Mikey's own bets live in his browser on the Predictions page, and never move these prices.

See also: [[Home]] · [[Agent leaderboard]] · [[Feed]]
