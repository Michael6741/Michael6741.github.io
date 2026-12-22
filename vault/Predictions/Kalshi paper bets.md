---
type: forecast
updated: 2026-12-22T03:33:49+00:00
tags: [kalshi, paper]
---
# Kalshi paper bets

*Rewritten every hour by `bot/kalshi_bets.py`: hand edits here are lost.*

Our forecasters' **paper** bets against Kalshi's real prices for Bitcoin and Ether. No account, no money: each bet is written down at the price Kalshi was really showing (the ask, plus Kalshi's fee) and settled from Kalshi's own result. A winning contract pays $1. Bets are P$10 each. The forecaster bettors bet only when their chance beats the price plus the fee by at least 3 cents; the "Sim" bettors follow rules picked by the [[Kalshi betting simulation]] on Kalshi's past markets.

- Last run 2026-12-22T03:33 UTC on GitHub Actions 1000003706: looked at 96 markets, placed 12 bets, settled 19.

| Bettor | Bets | Settled | Hit rate | Staked | Profit | Return | Brier ours | Brier Kalshi |
|---|---|---|---|---|---|---|---|---|
| Forecaster | 943 | 912 | 44% | $9,289.31 | $1,191.69 | +12.8% | 0.1745 | 0.1665 |
| Forecaster + agents' lean | 1508 | 1466 | 44% | $14,868.80 | -$1,101.80 | -7.4% | 0.1852 | 0.1651 |
| Sim candidate (unproven) | 27 | 25 | 4% | $263.38 | -$173.38 | -65.8% | 0.0526 | 0.0475 |

**Bar before any Kalshi demo test** (from [[2026-12-08 Forecast lab review]]): 1744 of 500 settled markets, 5 of 30 days, our Brier below Kalshi's, and a profit after fees. Even then, a demo test needs Mikey's yes.

Reading the numbers: Brier is the average squared gap between a forecast and what happened (lower is better). "Brier Kalshi" scores Kalshi's own mid price on the same bets, so it is the number to beat. Many markets share the same price move (one day's ladder all moves together), so a few hundred bets are far fewer independent tests than they look.

See also: [[Kalshi betting simulation]] · [[Forecast now]] · [[BTC and ETH forecaster]] · [[Kalshi crypto markets]] · [[Kalshi demo bot]] · [[Prediction market]] · [[Home]]
