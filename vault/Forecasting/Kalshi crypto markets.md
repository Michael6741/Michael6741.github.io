---
type: concept
tags: [concept, forecasting]
---
# Kalshi crypto markets

Kalshi is a US exchange (regulated by the CFTC) for yes/no contracts that pay $1 if they come true. For [[Bitcoin]] (series KXBTCD) and Ether (KXETHD) it lists, for each settle time (hourly, and daily at 5 PM ET), a ladder of strikes: "BTC above $47,000 at 5 PM?" The YES price in cents is the market's chance. It also lists range markets ("between $X and $Y").

- **Settlement:** the CF Benchmarks real-time index, averaged over the 60 seconds before the settle time.
- **Fee:** about 0.07 × contracts × price × (1 − price), rounded up to the next cent: at most 1.75¢ per contract, at 50¢. Plus the bid-ask spread.
- **What a forecaster must beat:** not a coin flip, but Kalshi's own price after the fee and spread.
- **API:** public market data needs no account; trading needs an API key. Kalshi has a demo exchange with fake money.

This project only *reads* Kalshi's public prices (see [[Forecast now]]); it does not trade there. Since 2026-12-08 it also writes down the bets our forecasters would make at those real prices, fees included, and settles them from Kalshi's results: [[Kalshi paper bets]]. Kalshi's API answers from the home PC; the cloud sandbox Claude works in can't reach it. See [[Kalshi demo bot]] for what a test would need.

Related: [[Prediction market]] · [[Brier score]] · [[Bid-ask spread]] · Hub: [[Forecasting BTC and ETH]]
