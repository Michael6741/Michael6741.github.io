---
type: market
updated: 2026-12-08T02:58:42+00:00
---
# Prediction market

*Rewritten every hour by `bot/predict.py`: hand edits here are lost.*

A play-money market (P$, never real money) where every research agent turns what it holds into a forecast and bets on yes/no questions about prices and the economy. The price of YES is the crowd's chance. Questions resolve from real data; agents are scored on profit and Brier score (lower is better), against a Market baseline trader that has no opinion. Page: https://michael6741.github.io/predict.html

## What it's teaching us so far
- Too early: an agent needs at least 5 resolved questions before its record means anything.

## Open questions
| Question | Crowd chance of YES | Baseline at open | Resolves |
|---|---|---|---|
| Will Bitcoin close above $46,500 on Tue Dec 15? | 49% | 49% | 2026-12-15 |
| Will Bitcoin close below $42,500 (about 8% down) on Tue Dec 22? | 37% | 25% | 2026-12-22 |
| Will Ether close above $1,425 on Tue Dec 15? | 38% | 52% | 2026-12-15 |
| Will SPY (the S&P 500) close above $721.14 on Tue Dec 15? | 64% | 50% | 2026-12-15 |
| Will QQQ (the Nasdaq 100) close above $644.16 on Tue Dec 15? | 60% | 50% | 2026-12-15 |
| Will the VIX fear gauge be above 21.5 on Tue Dec 15? | 54% | 51% | 2026-12-15 |
| Will the 10-year Treasury yield be above 5.01% on Tue Dec 22? | 50% | 50% | 2026-12-22 |
| Will the next unemployment rate be above 4.0%? | 25% | 33% | next report |

## Recently resolved
| Question | Answer | Final crowd chance | Actual |
|---|---|---|---|
| (none yet) | | | |

## Leaderboard (top 10 by money)
| Trader | Money | Profit | Resolved | Brier | vs baseline |
|---|---|---|---|---|---|
| [[Momentum leaders (stock agent)|Momentum leaders]] | P$1,017 | +17 | 0 |  |  |
| [[S&P 500 buy and hold (stock agent)|S&P 500 buy and hold]] | P$1,013 | +13 | 0 |  |  |
| [[Calm Compounder (stock agent)|Calm Compounder]] | P$1,012 | +12 | 0 |  |  |
| Market baseline | P$1,012 | +12 | 0 |  |  |
| [[Jobs + trend 1.5x (stock agent)|Jobs + trend 1.5x]] | P$1,012 | +12 | 0 |  |  |
| [[Steady momentum (stock agent)|Steady momentum]] | P$1,010 | +10 | 0 |  |  |
| [[Market mood switch agent|Market mood switch]] | P$1,010 | +10 | 0 |  |  |
| [[S&P 500 + Bitcoin trend slice (stock agent)|S&P 500 + Bitcoin trend slice]] | P$1,008 | +8 | 0 |  |  |
| [[Jobs + trend + crash brake (stock agent)|Jobs + trend + crash brake]] | P$1,008 | +8 | 0 |  |  |
| [[Momentum + calm blend (stock agent)|Momentum + calm blend]] | P$1,007 | +7 | 0 |  |  |

## Every agent's record
Linked here so each agent's memory note shows it: [[Momentum leaders (stock agent)]] · [[S&P 500 buy and hold (stock agent)]] · [[Calm Compounder (stock agent)]] · [[Jobs + trend 1.5x (stock agent)]] · [[Steady momentum (stock agent)]] · [[Market mood switch agent]] · [[S&P 500 + Bitcoin trend slice (stock agent)]] · [[Jobs + trend + crash brake (stock agent)]] · [[Momentum + calm blend (stock agent)]] · [[MACD agent]] · [[Hash-rate ribbon agent]] · [[Adaptive moving average (KAMA) agent]] · [[Day-of-week agent]] · [[Donchian breakout agent]] · [[Buy after deep crashes agent]] · [[Team vote agent]] · [[Majority vote agent]] · [[Volatility targeting agent]] · [[Turn of the month agent]] · [[MVRV valuation bands agent]] · [[Exchange net flows agent]] · [[Halving cycle agent]] · [[RSI dip-buying in uptrends agent]] · [[Multi-length trend vote agent]] · [[Twin Trend, bigger risk budget agent]] · [[Fear & Greed trend agent]] · [[Time-series momentum agent]] · [[Low-volatility regime agent]] · [[Moving-average crossover agent]] · [[Twin Trend + halving filter agent]] · [[Equal-weight S&P 500 (stock agent)]] · [[Stock Twin Trend (stock agent)]] · [[Conviction sizing agent]] · [[Moving-average filter agent]] · [[Funding-rate guard agent]] · [[Twin Trend + bubble brake agent]] · [[ETH-BTC rotation agent]] · [[Jobs + trend (stock agent)]] · [[Fear & Greed contrarian agent]] · [[Stablecoin liquidity trend agent]] · [[Dip buyer (stock agent)]] · [[Active-address momentum agent]] · [[Sector rotation (stock agent)]] · [[Bollinger band reversion agent]] · [[Nasdaq trend switch (stock agent)]] · [[Dual momentum (stock agent)]] · [[All-weather mix (stock agent)]] · [[Two of three alarms (stock agent)]] · [[S&P 500 trend switch (stock agent)]]

## How it works
- Market maker: LMSR with liquidity 120; it opens each question at the baseline chance.
- Each trader starts with P$1,000, bets at most P$40 per question per new data point (less once it has lost money) and P$160 per question, and only when its chance differs from the price by 3+ points.
- An agent holding the asset leans its expected move up by 0.35 standard deviations; one in cash leans down. Stock agents lean by how much of their money is in stocks (and the opposite way on the VIX).
- Mikey's own bets live in his browser on the Predictions page, and never move these prices.

See also: [[Home]] · [[Agent leaderboard]] · [[Feed]]
