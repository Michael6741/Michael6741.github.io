---
type: forecast
updated: 2026-12-20T22:29:23+00:00
tags: [kalshi, paper]
---
# Kalshi paper bets

*Rewritten every hour by `bot/kalshi_bets.py`: hand edits here are lost.*

Our forecasters' **paper** bets against Kalshi's real prices for Bitcoin and Ether. No account, no money: each bet is written down at the price Kalshi was really showing (the ask, plus Kalshi's fee) and settled from Kalshi's own result. A winning contract pays $1. Bets are P$10 each. The forecaster bettors bet only when their chance beats the price plus the fee by at least 3 cents; the "Sim" bettors follow rules picked by the [[Kalshi betting simulation]] on Kalshi's past markets.

- Last run 2026-12-20T22:29 UTC on GitHub Actions 1000003460: looked at 96 markets, placed 22 bets, settled 24.

| Bettor | Bets | Settled | Hit rate | Staked | Profit | Return | Brier ours | Brier Kalshi |
|---|---|---|---|---|---|---|---|---|
| Forecaster | 773 | 744 | 42% | $7,587.90 | $977.10 | +12.9% | 0.1793 | 0.1683 |
| Forecaster + agents' lean | 1196 | 1155 | 43% | $11,721.87 | -$910.87 | -7.8% | 0.1877 | 0.1654 |
| Sim candidate (unproven) | 25 | 23 | 4% | $242.26 | -$152.26 | -62.8% | 0.0569 | 0.0511 |

**Bar before any Kalshi demo test** (from [[2026-12-08 Forecast lab review]]): 1390 of 500 settled markets, 4 of 30 days, our Brier below Kalshi's, and a profit after fees. Even then, a demo test needs Mikey's yes.

Reading the numbers: Brier is the average squared gap between a forecast and what happened (lower is better). "Brier Kalshi" scores Kalshi's own mid price on the same bets, so it is the number to beat. Many markets share the same price move (one day's ladder all moves together), so a few hundred bets are far fewer independent tests than they look.

See also: [[Kalshi betting simulation]] · [[Forecast now]] · [[BTC and ETH forecaster]] · [[Kalshi crypto markets]] · [[Kalshi demo bot]] · [[Prediction market]] · [[Home]]
