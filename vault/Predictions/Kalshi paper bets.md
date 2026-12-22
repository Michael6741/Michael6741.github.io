---
type: forecast
updated: 2026-12-22T18:34:21+00:00
tags: [kalshi, paper]
---
# Kalshi paper bets

*Rewritten every hour by `bot/kalshi_bets.py`: hand edits here are lost.*

Our forecasters' **paper** bets against Kalshi's real prices for Bitcoin and Ether. No account, no money: each bet is written down at the price Kalshi was really showing (the ask, plus Kalshi's fee) and settled from Kalshi's own result. A winning contract pays $1. Bets are P$10 each. The forecaster bettors bet only when their chance beats the price plus the fee by at least 3 cents; the "Sim" bettors follow rules picked by the [[Kalshi betting simulation]] on Kalshi's past markets.

- Last run 2026-12-22T18:34 UTC on GitHub Actions 1000003836: looked at 64 markets, placed 20 bets, settled 17.

| Bettor | Bets | Settled | Hit rate | Staked | Profit | Return | Brier ours | Brier Kalshi |
|---|---|---|---|---|---|---|---|---|
| Forecaster | 1048 | 1003 | 45% | $10,209.33 | $1,191.67 | +11.7% | 0.1701 | 0.1638 |
| Forecaster + agents' lean | 1676 | 1625 | 45% | $16,478.14 | -$591.14 | -3.6% | 0.1849 | 0.1676 |
| Sim candidate (unproven) | 28 | 25 | 4% | $263.38 | -$173.38 | -65.8% | 0.0526 | 0.0475 |

**Bar before any Kalshi demo test** (from [[2026-12-08 Forecast lab review]]): 1922 of 500 settled markets, 6 of 30 days, our Brier below Kalshi's, and a profit after fees. Even then, a demo test needs Mikey's yes.

Reading the numbers: Brier is the average squared gap between a forecast and what happened (lower is better). "Brier Kalshi" scores Kalshi's own mid price on the same bets, so it is the number to beat. Many markets share the same price move (one day's ladder all moves together), so a few hundred bets are far fewer independent tests than they look.

See also: [[Kalshi betting simulation]] · [[Forecast now]] · [[BTC and ETH forecaster]] · [[Kalshi crypto markets]] · [[Kalshi demo bot]] · [[Prediction market]] · [[Home]]
