---
type: concept
tags: [concept, forecasting]
---
# Fat tails

Real price moves have more very small moves and more very big moves than a bell curve (normal distribution) predicts. For "above $X" questions this matters most on strikes far from today's price: a bell curve calls them near-impossible, and they keep happening. The fix used by the [[BTC and ETH forecaster]]: divide each past move by the volatility at the time, and use the shape of those standardised moves instead of a bell curve ("filtered historical simulation").

Related: [[Tail risk]] · [[Lesson - Real moves have fatter tails than a bell curve]] · Hub: [[Forecasting BTC and ETH]]
