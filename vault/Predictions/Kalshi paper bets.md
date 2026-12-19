---
type: forecast
updated: 2026-12-19T23:34:08+00:00
tags: [kalshi, paper]
---
# Kalshi paper bets

*Rewritten every hour by `bot/kalshi_bets.py`: hand edits here are lost.*

Our forecasters' **paper** bets against Kalshi's real prices for Bitcoin and Ether. No account, no money: each bet is written down at the price Kalshi was really showing (the ask, plus Kalshi's fee) and settled from Kalshi's own result. A winning contract pays $1. Bets are P$10 each. The forecaster bettors bet only when their chance beats the price plus the fee by at least 3 cents; the "Sim" bettors follow rules picked by the [[Kalshi betting simulation]] on Kalshi's past markets.

- Last run 2026-12-19T23:34 UTC on GitHub Actions 1000003256: looked at 96 markets, placed 13 bets, settled 18.

| Bettor | Bets | Settled | Hit rate | Staked | Profit | Return | Brier ours | Brier Kalshi |
|---|---|---|---|---|---|---|---|---|
| Forecaster | 648 | 624 | 45% | $6,352.20 | $1,278.80 | +20.1% | 0.1789 | 0.1691 |
| Forecaster + agents' lean | 987 | 951 | 43% | $9,636.88 | -$760.88 | -7.9% | 0.1922 | 0.1668 |
| Sim candidate (unproven) | 22 | 20 | 5% | $210.66 | -$120.66 | -57.3% | 0.0623 | 0.0561 |

**Bar before any Kalshi demo test** (from [[2026-12-08 Forecast lab review]]): 1139 of 500 settled markets, 3 of 30 days, our Brier below Kalshi's, and a profit after fees. Even then, a demo test needs Mikey's yes.

Reading the numbers: Brier is the average squared gap between a forecast and what happened (lower is better). "Brier Kalshi" scores Kalshi's own mid price on the same bets, so it is the number to beat. Many markets share the same price move (one day's ladder all moves together), so a few hundred bets are far fewer independent tests than they look.

See also: [[Kalshi betting simulation]] · [[Forecast now]] · [[BTC and ETH forecaster]] · [[Kalshi crypto markets]] · [[Kalshi demo bot]] · [[Prediction market]] · [[Home]]
