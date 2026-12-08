---
type: idea
status: inbox
added: 2026-12-08
source: "[[Forecast lab (Dec 2026)]]"
tags: [idea, forecasting]
---
# Implied volatility in the forecaster

Would mixing Deribit's DVOL ([[Implied volatility]]) into the [[BTC and ETH forecaster]]'s volatility estimate improve its "above $X" chances, especially at 1 day and 1 week, where the price-only model barely beat (or didn't beat) the naive one? Test: add DVOL as a fourth input to the HAR blend, fit on 2021-2023, score 2024 on, same ladders and block bootstrap as the lab. Data: `data/extra/dvol_BTC_1h.csv`, `dvol_ETH_1h.csv` (downloaded by the data job).

How: [[Forecast lab (Dec 2026)]] · [[Out-of-sample test]]
