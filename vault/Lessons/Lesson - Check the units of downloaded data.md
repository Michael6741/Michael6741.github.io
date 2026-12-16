---
type: lesson
date: 2026-12-16
tags: [lesson, data, kalshi]
---
# Lesson - Check the units of downloaded data

Kalshi sends older 15-minute markets (before Oct 16, 2026) from an archive that writes prices in dollars, while the newer feed writes cents. Our downloader divided everything by 100, so seven months of prices came out as 0–1¢. Nothing crashed: rules just never fired on that data, and an interim re-run quietly concluded that "the favourite lead faded". That conclusion was the bug talking.

The rule: **after any new download, look at the range of every price column month by month before running a test.** A price that should sit between 0 and 1 but never goes above 0.01 is a units problem, not a market. Same idea as "a backtest that looks too good is a bug": a result that suddenly changes when you add older data is a data check first.

Evidence: [[Kalshi research campaign (Dec 2026)]] · Related: [[Lesson - A limit order fills when you are wrong]]
