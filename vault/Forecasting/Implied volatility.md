---
type: concept
tags: [concept, forecasting]
---
# Implied volatility

The volatility that options prices imply: how big a move options traders are paying for. Deribit publishes it for [[Bitcoin|BTC]] and ETH as **DVOL** (like the VIX for crypto; a DVOL of 50 means about 50% a year, or roughly 2.6% a day). It looks forward (it can jump before a known event like a Fed meeting) where volatility measured from past prices only looks back. Market makers on Kalshi likely use it, so a forecaster that ignores it may be behind them.

The data job (`bot/fetch_extra.py`) downloads hourly DVOL since 2021 into `data/extra/dvol_*_1h.csv`. Tested in the [[Forecast lab (Dec 2026)]]: it added almost nothing on top of recent hourly price moves ([[Implied volatility in the forecaster]]).

Related: [[Volatility]] · [[Kalshi crypto markets]] · Hub: [[Forecasting BTC and ETH]]
