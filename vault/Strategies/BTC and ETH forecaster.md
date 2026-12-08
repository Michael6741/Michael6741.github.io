---
type: strategy
status: paper (play money only)
added: 2026-12-08
tags: [strategy, forecasting]
---
# BTC and ETH forecaster

A trader in the [[Prediction market]] that gives the chance [[Bitcoin]] or Ether finishes above a price at a set time. Code: `bot/forecaster.py` (settings frozen in `results/forecast_params.json` by `bot/forecast_lab.py`). Live odds: [[Forecast now]].

## How it thinks
1. **How jumpy is the price right now?** A mix of the last day's, week's and month's hourly moves (HAR blend; the mix was fitted on training years). See [[Volatility clustering]].
2. **What hour is it?** Over the last year, moves around the US stock market open were about 1.4-1.6 times an average hour's, and in the quietest hours about 0.7 times. Re-measured live from the last 365 days, because the pattern changes ([[Lesson - Crypto moves most when US markets open]]).
3. **How far could it go?** Scale the real shape of past moves (not a bell curve) by steps 1-2 ([[Fat tails]]).
4. **Which way?** It doesn't guess. Every chance is centred on today's price ([[Lesson - Direction is a coin flip, size is predictable]]).
5. Questions more than 2 days away: the last 60 daily moves with the real-tail shape of past weekly moves, because recent hourly volatility stopped helping there (no clear gain over the yardstick).

## How it bets
- Same rules as every agent: P$1,000 play money, bets only when its chance differs from the market price by 3+ points, at most P$40 per bet and P$160 per question.
- It re-checks every hour when there is a new hourly price (the other agents bet once per daily close).
- Scored by [[Brier score]] against the Market baseline on the [[Prediction market]] leaderboard.

## Track record
- Forecast lab, 2023-2026 (unseen): 5.0% (BTC) and 5.1% (ETH) better Brier than the naive bell curve at 1 hour; 1.5-1.8% at 1 day; no clear gain at 1 week. [[Forecast lab (Dec 2026)]]
- Against Kalshi's real prices: being logged hourly from 2026-12-08, read only. See [[Forecast now]].
- Paper bets at Kalshi's real prices (P$10 when its chance beats price + fee by 3¢), with a twin that leans with the crypto agents: [[Kalshi paper bets]].

Never trades real money. Changing that would need the bar in [[How the bot learns]] and Mikey's yes ([[2026-12-08 Forecast lab review]]).
Hub: [[Forecasting BTC and ETH]]
