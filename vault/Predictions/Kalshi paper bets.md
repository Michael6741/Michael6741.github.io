---
type: forecast
updated: 2026-12-21T18:34:02+00:00
tags: [kalshi, paper]
---
# Kalshi paper bets

*Rewritten every hour by `bot/kalshi_bets.py`: hand edits here are lost.*

Our forecasters' **paper** bets against Kalshi's real prices for Bitcoin and Ether. No account, no money: each bet is written down at the price Kalshi was really showing (the ask, plus Kalshi's fee) and settled from Kalshi's own result. A winning contract pays $1. Bets are P$10 each. The forecaster bettors bet only when their chance beats the price plus the fee by at least 3 cents; the "Sim" bettors follow rules picked by the [[Kalshi betting simulation]] on Kalshi's past markets.

- Last run 2026-12-21T18:34 UTC on GitHub Actions 1000003633: looked at 64 markets, placed 14 bets, settled 7.

| Bettor | Bets | Settled | Hit rate | Staked | Profit | Return | Brier ours | Brier Kalshi |
|---|---|---|---|---|---|---|---|---|
| Forecaster | 895 | 852 | 44% | $8,679.69 | $968.31 | +11.2% | 0.1734 | 0.1648 |
| Forecaster + agents' lean | 1413 | 1360 | 44% | $13,796.13 | -$971.13 | -7.0% | 0.1861 | 0.1652 |
| Sim candidate (unproven) | 25 | 23 | 4% | $242.26 | -$152.26 | -62.8% | 0.0569 | 0.0511 |

**Bar before any Kalshi demo test** (from [[2026-12-08 Forecast lab review]]): 1619 of 500 settled markets, 5 of 30 days, our Brier below Kalshi's, and a profit after fees. Even then, a demo test needs Mikey's yes.

Reading the numbers: Brier is the average squared gap between a forecast and what happened (lower is better). "Brier Kalshi" scores Kalshi's own mid price on the same bets, so it is the number to beat. Many markets share the same price move (one day's ladder all moves together), so a few hundred bets are far fewer independent tests than they look.

See also: [[Kalshi betting simulation]] · [[Forecast now]] · [[BTC and ETH forecaster]] · [[Kalshi crypto markets]] · [[Kalshi demo bot]] · [[Prediction market]] · [[Home]]
