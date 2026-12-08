---
type: index
tags: [hub, forecasting]
---
# Forecasting BTC and ETH

Start here for everything about predicting [[Bitcoin]] and Ether over hours and days, the way [[Kalshi crypto markets]] ask it: "will BTC be above $X at 5 PM?"

## The short answer
- **Direction is close to a coin flip.** Nothing we have calls up or down reliably over an hour, a day or a week. ([[Lesson - Direction is a coin flip, size is predictable]])
- **The size of the move is predictable.** Volatility clusters, follows the clock, and has fat tails. A model that uses this gives better chances for "above $X" than a naive bell curve. ([[Forecast lab (Dec 2026)]])
- **So the realistic edge is calibration, not prophecy:** being a little more right than the price about how likely each strike is. Whether that beats Kalshi's own prices (after fees) is being measured now, read only. ([[Forecast now]])

## Notes
- Study: [[Forecast lab (Dec 2026)]] · decision: [[2026-12-08 Forecast lab review]]
- The live forecaster: [[BTC and ETH forecaster]] · its odds every hour and the Kalshi comparison: [[Forecast now]]
- Where it plays: [[Prediction market]] (play money) and [[Kalshi paper bets]] (paper bets at Kalshi's real prices)
- Ideas to test next: [[Implied volatility in the forecaster]] · [[Kalshi demo bot]]

## Concepts
- [[Brier score]] · [[Calibration]] · [[Base rate]]
- [[Volatility]] · [[Volatility clustering]] · [[Fat tails]] · [[Implied volatility]]
- [[Kalshi crypto markets]] · [[Mean reversion]] · [[Look-ahead bias]] · [[Out-of-sample test]]

## Lessons
- [[Lesson - Direction is a coin flip, size is predictable]]
- [[Lesson - Crypto moves most when US markets open]]
- [[Lesson - Real moves have fatter tails than a bell curve]]
- [[Lesson - Short-term bounces are real but too small to trade]]

## How to read a Kalshi crypto market with this
1. Find the strike and the settle time (for example "BTC above $47,000 at 5 PM ET").
2. Look up the forecaster's chance for a nearby strike and time in [[Forecast now]].
3. Kalshi's YES price in cents is the market's chance. A gap smaller than the fee (about 0.07 × p × (1 − p), so up to 1.75¢ at 50¢) plus the spread is not an edge.
4. The forecaster doesn't know which way the price will go, so its edge, if any, is on strikes away from today's price, where a naive view of risk is most wrong.

See also: [[Home]] · [[How the bot learns]]
