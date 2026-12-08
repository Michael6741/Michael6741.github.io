---
type: research
date: 2026-12-08
tags: [research, forecasting]
---
# Forecast lab (Dec 2026)

**Question:** what actually predicts [[Bitcoin]] and Ether over the next hour, day and week, in the form a prediction market like [[Kalshi crypto markets|Kalshi]] asks it: "will the price be above $X at 5 PM?"
**Answer, in two lines:**
1. **Which way the price goes is close to a coin flip.** No signal we have (recent moves, trend, volatility, futures [[Funding rates|funding]], [[Fear and Greed index|Fear & Greed]], hour, weekday) called the direction reliably at 1 hour, 1 day or 1 week. The only real pattern is a tiny short-term bounce-back over 4 hours (52-54% right).
2. **How far it can move is predictable, and that is where the edge is.** A forecaster that measures today's jumpiness from hourly prices, knows which hours are busy, and uses the real shape of past moves beat the naive bell curve by about 5% (Brier score) at 1 hour and about 2% at 1 day, on data it never saw. At 1 week only the real shape of moves helped, a little, for BTC.

Hub: [[Forecasting BTC and ETH]] · Code: `bot/forecast_lab.py` · Numbers: `results/forecast_lab.json` · Live version: [[BTC and ETH forecaster]]

## How it was tested
- **Data:** hourly prices for the last 2 years (Yahoo), 4-hour Coinbase bars since 2017, Deribit DVOL hourly since 2021, funding rates since 2019, Fear & Greed since 2018.
- **Train, then test:** 4-hour bars: settings fit on 2017-2022, scored on 2023 to now. Hourly data: fit on the first year, scored on the last 12 months (Dec 2025 to Dec 2026). Nothing in the test years was used to pick anything ([[Out-of-sample test]], [[Look-ahead bias]]).
- **Scoring:** [[Brier score]] (and log loss), the way prediction markets are graded, plus a [[Calibration]] table: when the model says 70%, does it happen about 70% of the time?
- **Honest error bars:** a 1-week forecast made every 4 hours overlaps the next one, so the 95% ranges come from reshuffling whole weeks (block bootstrap). A result counts only if its whole range is better than the yardstick.

## Part A: will it be higher? (direction)
Yardstick: "the usual share of up moves" (about 51%). A combined model of all signals, re-fit every month on past data only:

| Coin | Horizon | Up share (test) | Model right | Brier: yardstick → model | Counts? | Best single signal |
|---|---|---|---|---|---|---|
| BTC | 1 hour | 49.3% | 51.3% | 0.2501 → 0.2499 | no | last hour fell → up, 51.8% |
| BTC | 4 hours | 51.2% | 52.0% | 0.2499 → 0.2491 | **yes, tiny** | last 4 hours fell → up, 54.1% |
| BTC | 1 day | 51.9% | 50.9% | 0.2497 → 0.2498 | no | last day fell → up, 52.0% (not significant) |
| BTC | 1 week | 52.4% | 51.1% | 0.2500 → 0.2519 | no (worse) | nothing |
| ETH | 1 hour | 49.8% | 51.7% | 0.2501 → 0.2499 | no | last hour fell → up, 52.4% |
| ETH | 4 hours | 50.8% | 52.3% | 0.2500 → 0.2491 | **yes, tiny** | last day fell → up, 53.5% |
| ETH | 1 day | 51.0% | 51.3% | 0.2501 → 0.2498 | no | last day fell → up, 52.3% (not significant) |
| ETH | 1 week | 50.2% | 48.4% | 0.2519 → 0.2534 | no (worse) | nothing |

What it means:
- A Brier of 0.25 is exactly what a coin flip scores. Every row sits at 0.249-0.253. The model's chances stayed between about 47% and 56%: it never found a moment it could be confident about.
- **Short-term reversal** (after a drop, a small bounce) is the one pattern that held on unseen years, at 4 hours. It is real but small: 54% right is not enough to pay [[Kalshi crypto markets|Kalshi's fee]] plus the spread on a 50/50 market (see [[Lesson - Fees eat fast trading]]).
- Trend, funding, Fear & Greed and volatility, which matter for [[Twin Trend]] over months, told us nothing about the next day or week. Hour-of-day and weekday up-shares did not repeat from the training year to the test year ([[Lesson - Calendar effects are noise]]).

## Part B: will it be above $X? (strike ladders)
For each forecast time, a ladder of 11 strikes from about 2 typical moves below the price to 2 above (like Kalshi's list of prices). Yardstick: **a bell curve sized by the last 60 daily moves**, which is what the [[Prediction market]] uses to open its questions. Brier score, lower is better; % = how much better than the yardstick; "n.s." = the 95% range includes zero.

| Coin | Horizon | Test years | Yardstick (bell curve) | Same volatility, real-tail shape | **Best: real-tail HAR** | Same chance every time |
|---|---|---|---|---|---|---|
| BTC | 1 hour | Dec 2025-Dec 2026 | 0.1217 | 0.1189 (+2.3%) | **0.1162 (+4.6%)** | 0.1191 (+2.2%) |
| BTC | 1 day (hourly data) | Dec 2025-Dec 2026 | 0.1335 | 0.1324 (+0.8%) | **0.1310 (+1.9%)** | 0.1325 (n.s.) |
| BTC | 1 day (4-hour data) | 2023-2026 | 0.0847 | 0.0838 (+1.1%) | **0.0833 (+1.7%)** | 0.0877 (3.5% worse) |
| BTC | 1 week | 2023-2026 | 0.0889 | **0.0880 (+1.0%)** | 0.0886 (n.s.) | 0.0928 (4.4% worse) |
| ETH | 1 hour | Dec 2025-Dec 2026 | 0.0994 | 0.0956 (+3.8%) | **0.0938 (+5.7%)** | 0.0971 (+2.3%) |
| ETH | 1 day (hourly data) | Dec 2025-Dec 2026 | 0.1067 | 0.1055 (+1.2%) | **0.1042 (+2.3%)** | 0.1069 (n.s.) |
| ETH | 1 day (4-hour data) | 2023-2026 | 0.0843 | 0.0835 (+1.0%) | **0.0831 (+1.5%)** | 0.0878 (4.2% worse) |
| ETH | 1 week | 2023-2026 | 0.0846 | 0.0844 (n.s.) | 0.0849 (n.s.) | 0.0892 (5.5% worse) |

The models compared (all with no guess about direction):
1. **Yardstick:** bell curve, last 60 daily moves.
2. **Real-tail shape:** instead of a textbook bell curve, use the shape of real past moves, rescaled by today's volatility ([[Fat tails]]). On its own this gave 1-4%.
3. **EWMA volatility:** recent moves count more (speed picked on training data: half a day for BTC hourly, up to 16 days for longer questions).
4. **HAR blend:** a fitted mix of the last day's, week's and month's hourly jumpiness ([[Volatility clustering]]: calm follows calm, storms follow storms). With the real-tail shape this was the best model for every question up to a day.
5. **Hour of day:** for 1-hour questions, scale for the hour ([[Lesson - Crypto moves most when US markets open]]). Worth about 0.3 points of BTC's 4.6.
6. **Reversal tilt:** nudge the centre using the last move. Did not help: the bounce is too small next to the size of moves.
7. **Options-implied volatility** (Deribit DVOL, 2021 on) added to the HAR blend: no real gain. Better for ETH 1 day on 4-hour data (0.0831 → 0.0827, a small but significant 0.4%), slightly worse for ETH 1 hour, a wash elsewhere. On its own, DVOL was worse than the price-only model at 1 hour. See [[Implied volatility in the forecaster]].
8. **Same chance every time** (ignore today's volatility): much worse at 1 day and 1 week. At 1 hour it still beat the yardstick, because a daily bell curve shrunk to one hour is badly shaped.

**At 1 week**, recent hourly volatility stopped helping: the last 60 daily moves were as good, and the real-tail shape added a little for BTC only.

**Calibration:** the best model's chances were honest. For BTC 1-hour, when it said 9.5% it happened 9.2%; 50.7% → 49.3%; 77.6% → 77.9%; 90.7% → 90.7%. The bell curve was overconfident on far-away strikes: for 1-week BTC strikes it called under 5% (0.9% on average), the price got there 2.7% of the time, three times as often.

The 95% ranges (block bootstrap over whole weeks) for every bold result are entirely above zero. The 1-hour and hourly-data 1-day results cover only one test year.

## What it does not tell us
- **Kalshi's real prices are not a naive bell curve.** Market makers there likely use options-implied volatility and live order flow. A 2-5% better Brier than a naive line is a necessary first step, not proof of profit against Kalshi. That is why the [[BTC and ETH forecaster]] now logs Kalshi's public prices every hour next to its own (read only) so we can score both on the same markets.
- One year of hourly test data is short. It should be re-run with Coinbase hourly history since 2017 once the data job gets it.
- Kalshi settles on the CF Benchmarks real-time index averaged over the last 60 seconds, not on Yahoo's hourly close. Near the strike that difference can flip a result; across many markets it washes out.

Lessons: [[Lesson - Direction is a coin flip, size is predictable]] · [[Lesson - Crypto moves most when US markets open]] · [[Lesson - Real moves have fatter tails than a bell curve]] · [[Lesson - Short-term bounces are real but too small to trade]] · [[Lesson - Great backtests can be fake]]
Review: [[2026-12-08 Forecast lab review]]
