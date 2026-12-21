---
type: forecast
updated: 2026-12-21T05:34:05+00:00
tags: [kalshi, paper]
---
# Kalshi paper bets

*Rewritten every hour by `bot/kalshi_bets.py`: hand edits here are lost.*

Our forecasters' **paper** bets against Kalshi's real prices for Bitcoin and Ether. No account, no money: each bet is written down at the price Kalshi was really showing (the ask, plus Kalshi's fee) and settled from Kalshi's own result. A winning contract pays $1. Bets are P$10 each. The forecaster bettors bet only when their chance beats the price plus the fee by at least 3 cents; the "Sim" bettors follow rules picked by the [[Kalshi betting simulation]] on Kalshi's past markets.

- Last run 2026-12-21T05:34 UTC on GitHub Actions 1000003522: looked at 96 markets, placed 11 bets, settled 12.

| Bettor | Bets | Settled | Hit rate | Staked | Profit | Return | Brier ours | Brier Kalshi |
|---|---|---|---|---|---|---|---|---|
| Forecaster | 825 | 789 | 44% | $8,039.32 | $1,057.68 | +13.2% | 0.1773 | 0.1676 |
| Forecaster + agents' lean | 1291 | 1247 | 44% | $12,649.33 | -$628.33 | -5.0% | 0.1854 | 0.165 |
| Sim candidate (unproven) | 25 | 23 | 4% | $242.26 | -$152.26 | -62.8% | 0.0569 | 0.0511 |

**Bar before any Kalshi demo test** (from [[2026-12-08 Forecast lab review]]): 1486 of 500 settled markets, 5 of 30 days, our Brier below Kalshi's, and a profit after fees. Even then, a demo test needs Mikey's yes.

Reading the numbers: Brier is the average squared gap between a forecast and what happened (lower is better). "Brier Kalshi" scores Kalshi's own mid price on the same bets, so it is the number to beat. Many markets share the same price move (one day's ladder all moves together), so a few hundred bets are far fewer independent tests than they look.

See also: [[Kalshi betting simulation]] · [[Forecast now]] · [[BTC and ETH forecaster]] · [[Kalshi crypto markets]] · [[Kalshi demo bot]] · [[Prediction market]] · [[Home]]
