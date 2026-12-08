---
type: idea
status: tested-worse
added: 2026-12-08
source: "[[Forecast lab (Dec 2026)]]"
tags: [idea, forecasting]
---
# Implied volatility in the forecaster

Would mixing Deribit's DVOL ([[Implied volatility]]) into the [[BTC and ETH forecaster]]'s volatility estimate improve its "above $X" chances, especially at 1 day and 1 week, where the price-only model barely beat (or didn't beat) the naive one? Test: add DVOL as a fourth input to the HAR blend, fit on 2021-2023, score 2024 on, same ladders and block bootstrap as the lab. Data: `data/extra/dvol_BTC_1h.csv`, `dvol_ETH_1h.csv` (downloaded by the data job).

How: [[Forecast lab (Dec 2026)]] · [[Out-of-sample test]]

## Result (2026-12-08)
**tested-worse (no meaningful gain).** Added to the HAR blend (fit 2021-2022, scored 2023-2026), DVOL left Brier scores within about 0.4% of the price-only model: slightly better for ETH (+0.1% at 1 hour, +0.4% at 1 day), slightly worse for [[Bitcoin|BTC]] at 1 hour, a wash for BTC at 1 day. DVOL alone was worse than the price-only model at 1 hour. Recent hourly prices already carry most of what options traders know about the next day. Worth re-testing for 1-week questions and around scheduled events (Fed days). Numbers: [[Forecast lab (Dec 2026)]]
