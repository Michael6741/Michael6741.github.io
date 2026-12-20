---
type: forecast
updated: 2026-12-20T19:33:43+00:00
tags: [kalshi, paper]
---
# Kalshi paper bets

*Rewritten every hour by `bot/kalshi_bets.py`: hand edits here are lost.*

Our forecasters' **paper** bets against Kalshi's real prices for Bitcoin and Ether. No account, no money: each bet is written down at the price Kalshi was really showing (the ask, plus Kalshi's fee) and settled from Kalshi's own result. A winning contract pays $1. Bets are P$10 each. The forecaster bettors bet only when their chance beats the price plus the fee by at least 3 cents; the "Sim" bettors follow rules picked by the [[Kalshi betting simulation]] on Kalshi's past markets.

- Last run 2026-12-20T19:33 UTC on GitHub Actions 1000003436: looked at 64 markets, placed 18 bets, settled 25.

| Bettor | Bets | Settled | Hit rate | Staked | Profit | Return | Brier ours | Brier Kalshi |
|---|---|---|---|---|---|---|---|---|
| Forecaster | 756 | 720 | 43% | $7,340.18 | $946.82 | +12.9% | 0.1788 | 0.1677 |
| Forecaster + agents' lean | 1162 | 1122 | 43% | $11,382.54 | -$1,126.54 | -9.9% | 0.1877 | 0.1642 |
| Sim candidate (unproven) | 23 | 20 | 5% | $210.66 | -$120.66 | -57.3% | 0.0623 | 0.0561 |

**Bar before any Kalshi demo test** (from [[2026-12-08 Forecast lab review]]): 1346 of 500 settled markets, 4 of 30 days, our Brier below Kalshi's, and a profit after fees. Even then, a demo test needs Mikey's yes.

Reading the numbers: Brier is the average squared gap between a forecast and what happened (lower is better). "Brier Kalshi" scores Kalshi's own mid price on the same bets, so it is the number to beat. Many markets share the same price move (one day's ladder all moves together), so a few hundred bets are far fewer independent tests than they look.

See also: [[Kalshi betting simulation]] · [[Forecast now]] · [[BTC and ETH forecaster]] · [[Kalshi crypto markets]] · [[Kalshi demo bot]] · [[Prediction market]] · [[Home]]
