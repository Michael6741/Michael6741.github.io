---
type: research
date: 2026-12-08
tags: [research, forecasting]
---
# Forecast lab (Dec 2026)

**Question:** what actually predicts [[Bitcoin]] and Ether over the next hour, day and week, in the form a prediction market like [[Kalshi crypto markets|Kalshi]] asks it: "will the price be above $X at 5 PM?"
**Answer, in two lines:**
1. **Which way the price goes is close to a coin flip.** No signal we have (recent moves, trend, volatility, futures [[Funding rates|funding]], [[Fear and Greed index|Fear & Greed]], hour, weekday) called the direction well at 1 hour, 1 day or 1 week. The only real pattern is a small bounce-back after short drops (52-54% right over the next 1-4 hours).
2. **How far it can move is predictable, and that is where the edge is.** A forecaster that measures today's jumpiness from hourly prices, knows which hours are busy, and uses the real shape of past moves beat the naive bell curve by **5% (Brier score) at 1 hour** and **about 1.5-2% at 1 day**, over four years it never saw (2023-2026). At 1 week nothing clearly beat the simple version.

Hub: [[Forecasting BTC and ETH]] · Code: `bot/forecast_lab.py` · Numbers: `results/forecast_lab.json` · Live version: [[BTC and ETH forecaster]]

## How it was tested
- **Data:** hourly Coinbase prices since Dec 2016 (87,000 hours per coin), Deribit DVOL implied volatility hourly since 2021, funding rates since 2019, Fear & Greed since 2018.
- **Train, then test:** every setting (volatility speed, the day/week/month mix, the tail shape, signal directions) was fit on **2017-2022** and frozen; everything below is scored on **2023 to Dec 2026**. The one exception is the hour-of-day pattern, re-measured each month from the 365 days before it (as the live forecaster does), because it changes over the years. Nothing in a test month was used to forecast it ([[Out-of-sample test]], [[Look-ahead bias]]).
- **Scoring:** [[Brier score]] (and log loss), the way prediction markets are graded, plus a [[Calibration]] table: when the model says 70%, does it happen about 70% of the time?
- **Honest error bars:** forecasts made every hour overlap, so the 95% ranges come from reshuffling whole weeks (block bootstrap). A result counts only if its whole range is better than the yardstick ("n.s." = not significant).

## Part A: will it be higher? (direction)
Yardstick: "the usual share of up moves" (about 51%). A combined model of all signals, re-fit every month on past data only:

| Coin | Horizon | Up share (test) | Model right | Brier: yardstick → model | Counts? | Best single signal (test) |
|---|---|---|---|---|---|---|
| BTC | 1 hour | 50.6% | 52.5% | 0.2500 → 0.2490 | yes, tiny | last 4 hours fell → up, 52.4% |
| BTC | 4 hours | 51.2% | 52.0% | 0.2499 → 0.2492 | yes, tiny | last 4 hours fell → up, 54.1% |
| BTC | 1 day | 51.9% | 50.8% | 0.2497 → 0.2499 | no | last day fell → up, 51.9% (n.s.) |
| BTC | 1 week | 51.8% | 49.8% | 0.2505 → 0.2529 | no (worse) | nothing |
| ETH | 1 hour | 50.5% | 52.3% | 0.2500 → 0.2491 | yes, tiny | last hour fell → up, 52.6% |
| ETH | 4 hours | 50.7% | 52.3% | 0.2500 → 0.2491 | yes, tiny | last day fell → up, 53.5% |
| ETH | 1 day | 51.0% | 51.3% | 0.2501 → 0.2498 | no | last day fell → up, 52.2% (n.s.) |
| ETH | 1 week | 49.8% | 47.2% | 0.2518 → 0.2530 | no (worse) | nothing |

What it means:
- A Brier of 0.25 is exactly what a coin flip scores. Every row sits at 0.249-0.253. The model's chances stayed between about 47% and 57%: it never found a moment it could be confident about.
- **Short-term reversal** (after a drop, a small bounce) is the one pattern that held on unseen years, at 1 and 4 hours. It is real but small: 52-54% right is not enough to pay [[Kalshi crypto markets|Kalshi's fee]] plus the spread on a 50/50 market ([[Lesson - Short-term bounces are real but too small to trade]]).
- Trend, funding, Fear & Greed and volatility, which matter for [[Twin Trend]] over months, told us nothing about the next hour, day or week (all within 49-51%, none significant). Hour-of-day up-shares barely repeated from training to test (correlation about 0.2) ([[Lesson - Calendar effects are noise]]).

## Part B: will it be above $X? (strike ladders)
For each forecast time, a ladder of 11 strikes from about 2 typical moves below the price to 2 above (like Kalshi's list of prices). Yardstick: **a bell curve sized by the last 60 daily moves**, which is what the [[Prediction market]] uses to open its questions. Brier score, lower is better; % = how much better than the yardstick.

| Coin | Horizon | Yardstick (bell curve) | Same volatility, real-tail shape | Real-tail HAR (the forecaster) | Same chance every time |
|---|---|---|---|---|---|
| BTC | 1 hour | 0.0767 | 0.0746 (+2.7%) | **0.0728 (+5.0%)** | 0.0771 (0.6% worse) |
| BTC | 1 day (hourly data) | 0.0853 | 0.0844 (+1.0%) | **0.0837 (+1.8%)** | 0.0882 (3.4% worse) |
| BTC | 1 day (4-hour data) | 0.0854 | 0.0845 (+1.0%) | **0.0839 (+1.8%)** | 0.0883 (3.4% worse) |
| BTC | 1 week | 0.0900 | 0.0892 (n.s.) | 0.0897 (n.s.) | 0.0938 (4.2% worse) |
| ETH | 1 hour | 0.0804 | 0.0778 (+3.2%) | **0.0763 (+5.1%)** | 0.0811 (1.0% worse) |
| ETH | 1 day (hourly data) | 0.0844 | 0.0836 (+1.0%) | **0.0832 (+1.5%)** | 0.0879 (4.1% worse) |
| ETH | 1 day (4-hour data) | 0.0848 | 0.0839 (+1.0%) | **0.0834 (+1.6%)** | 0.0882 (4.1% worse) |
| ETH | 1 week | 0.0850 | 0.0849 (n.s.) | 0.0854 (n.s.) | 0.0896 (5.5% worse) |

The models compared (all with no guess about direction):
1. **Yardstick:** bell curve, last 60 daily moves.
2. **Real-tail shape:** instead of a textbook bell curve, use the shape of real past moves, rescaled by today's volatility ([[Fat tails]]). On its own: about +1% at 1 day, +3% at 1 hour.
3. **EWMA volatility:** recent moves count more (speed picked on 2017-2022: half a day to 2 days for hourly questions, 8-16 days for longer ones).
4. **HAR blend:** a fitted mix of the last day's, week's and month's hourly jumpiness ([[Volatility clustering]]: calm follows calm, storms follow storms). With the real-tail shape this was the best model for every question up to a day.
5. **Hour of day:** for 1-hour questions, scale for the hour, re-measured monthly from the last year ([[Lesson - Crypto moves most when US markets open]]). Worth about 0.4-0.5 of the 5 points.
6. **Reversal tilt:** nudge the centre using the last move. No gain: the bounce is too small next to the size of moves.
7. **Options-implied volatility** (Deribit DVOL) added to the HAR blend: **no meaningful gain**. Slightly better for ETH (+0.1% at 1 hour, +0.4% at 1 day), slightly worse for BTC at 1 hour, a wash for BTC at 1 day. DVOL alone was worse than the price-only model at 1 hour. See [[Implied volatility in the forecaster]].
8. **Same chance every time** (ignore today's volatility): much worse at 1 day and 1 week. Knowing today's volatility is most of the game.

**At 1 week**, recent hourly volatility stopped helping and no model was clearly better than the yardstick. The forecaster uses the last 60 daily moves with the real-tail shape there.

**Calibration:** the forecaster's chances were honest. For BTC 1-hour, when it said 9.2% it happened 10.0%; 50.8% → 50.6%; 79.0% → 77.9%; 90.8% → 90.0%. The bell curve was overconfident on far-away strikes: for 1-week BTC strikes it called under 5% (0.9% on average), the price got there 2.7% of the time, three times as often ([[Lesson - Real moves have fatter tails than a bell curve]]). Near the price, ETH's 1-day and 1-week chances in the 30-45% range came true less often than said (about 32% said, 28-29% happened at 1 day; worse at 1 week), a known weak spot.

## What it does not tell us
- **Kalshi's real prices are not a naive bell curve.** Market makers there likely use options and live order flow. Beating a naive line by 2-5% is a necessary first step, not proof of profit against Kalshi. That is why the [[BTC and ETH forecaster]] now logs Kalshi's public prices every hour next to its own (read only), to score both on the same markets ([[Forecast now]]).
- Kalshi settles on the CF Benchmarks real-time index averaged over the last 60 seconds, not on Coinbase's hourly close. Near the strike that can flip a result; across many markets it washes out.
- 2023-2026 was mostly a bull market with a 2026 slide. A different kind of market could change the numbers.

Lessons: [[Lesson - Direction is a coin flip, size is predictable]] · [[Lesson - Crypto moves most when US markets open]] · [[Lesson - Real moves have fatter tails than a bell curve]] · [[Lesson - Short-term bounces are real but too small to trade]] · [[Lesson - Great backtests can be fake]]
Review: [[2026-12-08 Forecast lab review]]
