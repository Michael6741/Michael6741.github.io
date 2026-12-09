---
type: market
updated: 2026-12-09T05:52:11+00:00
---
# Prediction market

*Rewritten every hour by `bot/predict.py`: hand edits here are lost.*

A play-money market (P$, never real money) where every research agent turns what it holds into a forecast and bets on yes/no questions about prices and the economy. The price of YES is the crowd's chance. Questions resolve from real data; agents are scored on profit and Brier score (lower is better), against a Market baseline trader that has no opinion. Page: https://michael6741.github.io/predict.html

## What it's teaching us so far
- Too early: an agent needs at least 5 resolved questions before its record means anything.

## Open questions
| Question | Crowd chance of YES | Baseline at open | Resolves |
|---|---|---|---|
| Will Bitcoin close above $46,500 on Tue Dec 15? | 59% | 49% | 2026-12-15 |
| Will Bitcoin close below $42,500 (about 8% down) on Tue Dec 22? | 21% | 25% | 2026-12-22 |
| Will Ether close above $1,425 on Tue Dec 15? | 35% | 52% | 2026-12-15 |
| Will SPY (the S&P 500) close above $721.14 on Tue Dec 15? | 69% | 50% | 2026-12-15 |
| Will QQQ (the Nasdaq 100) close above $644.16 on Tue Dec 15? | 46% | 50% | 2026-12-15 |
| Will the VIX fear gauge be above 21.5 on Tue Dec 15? | 47% | 51% | 2026-12-15 |
| Will the 10-year Treasury yield be above 5.01% on Tue Dec 22? | 50% | 50% | 2026-12-22 |
| Will the next unemployment rate be above 4.0%? | 25% | 33% | next report |
| Will Bitcoin close above $47,500 on Wed Dec 9? (1-day, Kalshi-style) | 31% | 51% | 2026-12-09 |
| Will Ether close above $1,430 on Wed Dec 9? (1-day, Kalshi-style) | 35% | 53% | 2026-12-09 |

## Recently resolved
| Question | Answer | Final crowd chance | Actual |
|---|---|---|---|
| (none yet) | | | |

## Leaderboard (top 10 by money)
| Trader | Money | Profit | Resolved | Brier | vs baseline |
|---|---|---|---|---|---|
| [[Multi-length trend vote agent|Multi-length trend vote]] | P$1,037 | +37 | 0 |  |  |
| [[S&P 500 + Bitcoin trend slice (stock agent)|S&P 500 + Bitcoin trend slice]] | P$1,027 | +27 | 0 |  |  |
| [[Steady momentum (stock agent)|Steady momentum]] | P$1,026 | +26 | 0 |  |  |
| [[Adaptive moving average (KAMA) agent|Adaptive moving average (KAMA)]] | P$1,023 | +23 | 0 |  |  |
| [[Jobs + trend 1.5x (stock agent)|Jobs + trend 1.5x]] | P$1,023 | +23 | 0 |  |  |
| [[Hash-rate ribbon agent|Hash-rate ribbon]] | P$1,018 | +18 | 0 |  |  |
| [[RSI dip-buying in uptrends agent|RSI dip-buying in uptrends]] | P$1,016 | +16 | 0 |  |  |
| [[Exchange net flows agent|Exchange net flows]] | P$1,015 | +15 | 0 |  |  |
| [[Low-volatility regime agent|Low-volatility regime]] | P$1,014 | +14 | 0 |  |  |
| [[MVRV valuation bands agent|MVRV valuation bands]] | P$1,012 | +12 | 0 |  |  |

## Every agent's record
Linked here so each agent's memory note shows it: [[Multi-length trend vote agent]] · [[S&P 500 + Bitcoin trend slice (stock agent)]] · [[Steady momentum (stock agent)]] · [[Adaptive moving average (KAMA) agent]] · [[Jobs + trend 1.5x (stock agent)]] · [[Hash-rate ribbon agent]] · [[RSI dip-buying in uptrends agent]] · [[Exchange net flows agent]] · [[Low-volatility regime agent]] · [[MVRV valuation bands agent]] · [[Dip buyer (stock agent)]] · [[Twin Trend + halving filter agent]] · [[Team vote agent]] · [[Calm Compounder (stock agent)]] · [[Volatility targeting agent]] · [[Day-of-week agent]] · [[Jobs + trend (stock agent)]] · [[Momentum + calm blend (stock agent)]] · [[Majority vote agent]] · [[Turn of the month agent]] · [[Time-series momentum agent]] · [[Market mood switch agent]] · [[Sector rotation (stock agent)]] · [[Momentum leaders (stock agent)]] · [[Active-address momentum agent]] · [[Jobs + trend + crash brake (stock agent)]] · [[Donchian breakout agent]] · [[Fear & Greed contrarian agent]] · [[All-weather mix (stock agent)]] · [[Fear & Greed trend agent]] · [[Moving-average filter agent]] · [[Twin Trend, bigger risk budget agent]] · [[S&P 500 buy and hold (stock agent)]] · [[ETH-BTC rotation agent]] · [[Moving-average crossover agent]] · [[Stablecoin liquidity trend agent]] · [[Buy after deep crashes agent]] · [[Equal-weight S&P 500 (stock agent)]] · [[Funding-rate guard agent]] · [[Halving cycle agent]] · [[MACD agent]] · [[BTC and ETH forecaster]] · [[Twin Trend + bubble brake agent]] · [[Conviction sizing agent]] · [[Stock Twin Trend (stock agent)]] · [[Nasdaq trend switch (stock agent)]] · [[Two of three alarms (stock agent)]] · [[Dual momentum (stock agent)]] · [[S&P 500 trend switch (stock agent)]] · [[Bollinger band reversion agent]]

## How it works
- Market maker: LMSR with liquidity 120; it opens each question at the baseline chance.
- Each trader starts with P$1,000, bets at most P$40 per question per new data point (less once it has lost money) and P$160 per question, and only when its chance differs from the price by 3+ points.
- An agent holding the asset leans its expected move up by 0.35 standard deviations; one in cash leans down. Stock agents lean by how much of their money is in stocks (and the opposite way on the VIX).
- The [[BTC and ETH forecaster]] doesn't lean on holdings: it prices BTC/ETH questions from hourly volatility (see [[Forecast lab (Dec 2026)]]) and may re-bet once per new hourly price. Everyone forecasts from the latest hourly price.
- Mikey's own bets live in his browser on the Predictions page, and never move these prices.

See also: [[Home]] · [[Agent leaderboard]] · [[Feed]]
