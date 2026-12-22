---
type: forecast
updated: 2026-12-22T20:33:52+00:00
tags: [kalshi, paper]
---
# Kalshi paper bets

*Rewritten every hour by `bot/kalshi_bets.py`: hand edits here are lost.*

Our forecasters' **paper** bets against Kalshi's real prices for Bitcoin and Ether. No account, no money: each bet is written down at the price Kalshi was really showing (the ask, plus Kalshi's fee) and settled from Kalshi's own result. A winning contract pays $1. Bets are P$10 each. The forecaster bettors bet only when their chance beats the price plus the fee by at least 3 cents; the "Sim" bettors follow rules picked by the [[Kalshi betting simulation]] on Kalshi's past markets.

- Last run 2026-12-22T20:33 UTC on GitHub Actions 1000003850: looked at 64 markets, placed 34 bets, settled 17.

| Bettor | Bets | Settled | Hit rate | Staked | Profit | Return | Brier ours | Brier Kalshi |
|---|---|---|---|---|---|---|---|---|
| Forecaster | 1073 | 1021 | 45% | $10,394.02 | $1,267.98 | +12.2% | 0.1692 | 0.1635 |
| Forecaster + agents' lean | 1702 | 1644 | 45% | $16,673.41 | -$726.41 | -4.4% | 0.1847 | 0.1671 |
| Sim candidate (unproven) | 28 | 25 | 4% | $263.38 | -$173.38 | -65.8% | 0.0526 | 0.0475 |

**Bar before any Kalshi demo test** (from [[2026-12-08 Forecast lab review]]): 1949 of 500 settled markets, 6 of 30 days, our Brier below Kalshi's, and a profit after fees. Even then, a demo test needs Mikey's yes.

Reading the numbers: Brier is the average squared gap between a forecast and what happened (lower is better). "Brier Kalshi" scores Kalshi's own mid price on the same bets, so it is the number to beat. Many markets share the same price move (one day's ladder all moves together), so a few hundred bets are far fewer independent tests than they look.

See also: [[Kalshi betting simulation]] · [[Forecast now]] · [[BTC and ETH forecaster]] · [[Kalshi crypto markets]] · [[Kalshi demo bot]] · [[Prediction market]] · [[Home]]
