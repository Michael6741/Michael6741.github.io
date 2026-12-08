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
**tested-worse (no real gain).** Added to the HAR blend, DVOL left Brier scores within noise of the price-only model: a small significant gain for ETH 1 day on 4-hour data (0.0831 → 0.0827), slightly worse for ETH 1 hour, a wash for BTC. DVOL alone was worse than the price-only model at 1 hour. Recent hourly prices already carry most of what options traders know about the next day. Worth re-testing for 1-week questions and around scheduled events (Fed days). Numbers: [[Forecast lab (Dec 2026)]]
