---
type: review
date: 2026-12-08
decision: "Forecaster added to the play-money prediction market and a read-only Kalshi price log started; Twin Trend and all real/paper trading unchanged; no Kalshi trading"
tags: [review, forecasting]
---
# 2026-12-08 Forecast lab review

**Question:** can we predict whether [[Bitcoin]] and Ether finish above a price at a set time (Kalshi-style), and how?
**Tested:** 9 signals and a combined model for direction at 1 hour, 4 hours, 1 day and 1 week; 9 ways of turning recent prices (and options-implied volatility) into a chance of "above $X", on ladders of 11 strikes. Train on 2017-2022, score on 2023-2026. Full numbers: [[Forecast lab (Dec 2026)]].
**Result:**
- Direction: coin flip at every horizon. A small bounce-back after short drops is real (52-54% over 1-4 hours) but too small to pay fees.
- "Above $X": a volatility model from hourly data (HAR blend, real-tail shape, hour-of-day) beat the naive bell curve by about 5% (1 hour) and 1.5-2% (1 day) in Brier score, on 2023-2026 data it never saw, with honest calibration. At 1 week nothing clearly beat the simple version. Options-implied volatility (DVOL) added almost nothing.
**Decision:**
- New trader in the [[Prediction market]]: the [[BTC and ETH forecaster]]. New 1-day Bitcoin and Ether questions (Kalshi-style). All traders and new questions now use the latest hourly price, so the forecaster can only win on its volatility model, not on fresher data.
- New read-only Kalshi watch: every hour, log Kalshi's public bid/ask for the next BTC and ETH "above $X" markets next to the forecaster's chance, and score both when they settle ([[Forecast now]]).
- No change to [[Twin Trend]], the Alpaca accounts, or any real money. No Kalshi account, key or trading.
**What would justify a Kalshi demo bot (fake money):** after at least 500 settled Kalshi markets over 30+ days, the forecaster's Brier is below Kalshi's mid price, and its paper trades (after fee and spread) are positive. Then ask Mikey. Real money is a separate, later decision.
Lessons: [[Lesson - Direction is a coin flip, size is predictable]] · [[Lesson - Crypto moves most when US markets open]] · [[Lesson - Real moves have fatter tails than a bell curve]] · [[Lesson - Short-term bounces are real but too small to trade]]
