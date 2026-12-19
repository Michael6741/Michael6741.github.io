---
type: forecast
updated: 2026-12-19T14:36:24+00:00
tags: [kalshi, paper]
---
# Kalshi paper bets

*Rewritten every hour by `bot/kalshi_bets.py`: hand edits here are lost.*

Our forecasters' **paper** bets against Kalshi's real prices for Bitcoin and Ether. No account, no money: each bet is written down at the price Kalshi was really showing (the ask, plus Kalshi's fee) and settled from Kalshi's own result. A winning contract pays $1. Bets are P$10 each. The forecaster bettors bet only when their chance beats the price plus the fee by at least 3 cents; the "Sim" bettors follow rules picked by the [[Kalshi betting simulation]] on Kalshi's past markets.

- Last run 2026-12-19T14:36 UTC on GitHub Actions 1000003177: looked at 64 markets, placed 21 bets, settled 37.

| Bettor | Bets | Settled | Hit rate | Staked | Profit | Return | Brier ours | Brier Kalshi |
|---|---|---|---|---|---|---|---|---|
| Forecaster | 564 | 521 | 48% | $5,286.53 | $1,111.47 | +21.0% | 0.1715 | 0.1713 |
| Forecaster + agents' lean | 904 | 849 | 44% | $8,587.87 | -$689.87 | -8.0% | 0.1893 | 0.1695 |
| Sim candidate (unproven) | 20 | 13 | 8% | $137.05 | -$47.05 | -34.3% | 0.0719 | 0.0744 |

**Bar before any Kalshi demo test** (from [[2026-12-08 Forecast lab review]]): 1011 of 500 settled markets, 3 of 30 days, our Brier below Kalshi's, and a profit after fees. Even then, a demo test needs Mikey's yes.

Reading the numbers: Brier is the average squared gap between a forecast and what happened (lower is better). "Brier Kalshi" scores Kalshi's own mid price on the same bets, so it is the number to beat. Many markets share the same price move (one day's ladder all moves together), so a few hundred bets are far fewer independent tests than they look.

See also: [[Kalshi betting simulation]] · [[Forecast now]] · [[BTC and ETH forecaster]] · [[Kalshi crypto markets]] · [[Kalshi demo bot]] · [[Prediction market]] · [[Home]]
