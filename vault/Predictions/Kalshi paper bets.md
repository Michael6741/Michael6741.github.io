---
type: forecast
updated: 2026-12-20T04:33:57+00:00
tags: [kalshi, paper]
---
# Kalshi paper bets

*Rewritten every hour by `bot/kalshi_bets.py`: hand edits here are lost.*

Our forecasters' **paper** bets against Kalshi's real prices for Bitcoin and Ether. No account, no money: each bet is written down at the price Kalshi was really showing (the ask, plus Kalshi's fee) and settled from Kalshi's own result. A winning contract pays $1. Bets are P$10 each. The forecaster bettors bet only when their chance beats the price plus the fee by at least 3 cents; the "Sim" bettors follow rules picked by the [[Kalshi betting simulation]] on Kalshi's past markets.

- Last run 2026-12-20T04:33 UTC on GitHub Actions 1000003298: looked at 96 markets, placed 13 bets, settled 13.

| Bettor | Bets | Settled | Hit rate | Staked | Profit | Return | Brier ours | Brier Kalshi |
|---|---|---|---|---|---|---|---|---|
| Forecaster | 676 | 647 | 44% | $6,590.87 | $1,102.13 | +16.7% | 0.1775 | 0.1672 |
| Forecaster + agents' lean | 1032 | 994 | 43% | $10,076.73 | -$899.73 | -8.9% | 0.1903 | 0.1651 |
| Sim candidate (unproven) | 22 | 20 | 5% | $210.66 | -$120.66 | -57.3% | 0.0623 | 0.0561 |

**Bar before any Kalshi demo test** (from [[2026-12-08 Forecast lab review]]): 1190 of 500 settled markets, 4 of 30 days, our Brier below Kalshi's, and a profit after fees. Even then, a demo test needs Mikey's yes.

Reading the numbers: Brier is the average squared gap between a forecast and what happened (lower is better). "Brier Kalshi" scores Kalshi's own mid price on the same bets, so it is the number to beat. Many markets share the same price move (one day's ladder all moves together), so a few hundred bets are far fewer independent tests than they look.

See also: [[Kalshi betting simulation]] · [[Forecast now]] · [[BTC and ETH forecaster]] · [[Kalshi crypto markets]] · [[Kalshi demo bot]] · [[Prediction market]] · [[Home]]
