---
type: strategy
status: paper (play money only)
added: 2026-12-08
tags: [strategy, forecasting]
---
# BTC and ETH forecaster

A trader in the [[Prediction market]] that gives the chance Bitcoin or Ether finishes above a price at a set time. Code: `bot/forecaster.py` (settings frozen in `results/forecast_params.json` by `bot/forecast_lab.py`). Live odds: [[Forecast now]].

## How it thinks
1. **How jumpy is the price right now?** A mix of the last day's, week's and month's hourly moves (HAR blend; the mix was fitted on training years). See [[Volatility clustering]].
2. **What hour is it?** Moves around the US stock market open are about 1.4-1.5 times an average hour's; in the quiet Asian-night hours about 0.75 times ([[Lesson - Crypto moves most when US markets open]]).
3. **How far could it go?** Scale the real shape of past moves (not a bell curve) by steps 1-2 ([[Fat tails]]).
4. **Which way?** It doesn't guess. Every chance is centred on today's price ([[Lesson - Direction is a coin flip, size is predictable]]).
5. Questions more than 2 days away: a plain bell curve from the last 60 daily moves, because the lab found nothing better there.

## How it bets
- Same rules as every agent: P$1,000 play money, bets only when its chance differs from the market price by 3+ points, at most P$40 per bet and P$160 per question.
- It re-checks every hour when there is a new hourly price (the other agents bet once per daily close).
- Scored by [[Brier score]] against the Market baseline on the [[Prediction market]] leaderboard.

## Track record
- Forecast lab, unseen year: 2.3% (BTC) and 2.0% (ETH) better Brier than the naive bell curve at 1 hour; about 1% at 1 day. [[Forecast lab (Dec 2026)]]
- Against Kalshi's real prices: being logged hourly from 2026-12-08, read only. See [[Forecast now]].
- Paper bets at Kalshi's real prices (P$10 when its chance beats price + fee by 3¢), with a twin that leans with the crypto agents: [[Kalshi paper bets]].

Never trades real money. Changing that would need the bar in [[How the bot learns]] and Mikey's yes ([[2026-12-08 Forecast lab review]]).
Hub: [[Forecasting BTC and ETH]]
