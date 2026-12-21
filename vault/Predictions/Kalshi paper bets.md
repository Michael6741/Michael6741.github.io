---
type: forecast
updated: 2026-12-21T15:33:56+00:00
tags: [kalshi, paper]
---
# Kalshi paper bets

*Rewritten every hour by `bot/kalshi_bets.py`: hand edits here are lost.*

Our forecasters' **paper** bets against Kalshi's real prices for Bitcoin and Ether. No account, no money: each bet is written down at the price Kalshi was really showing (the ask, plus Kalshi's fee) and settled from Kalshi's own result. A winning contract pays $1. Bets are P$10 each. The forecaster bettors bet only when their chance beats the price plus the fee by at least 3 cents; the "Sim" bettors follow rules picked by the [[Kalshi betting simulation]] on Kalshi's past markets.

- Last run 2026-12-21T15:33 UTC on GitHub Actions 1000003601: looked at 64 markets, placed 10 bets, settled 20.

| Bettor | Bets | Settled | Hit rate | Staked | Profit | Return | Brier ours | Brier Kalshi |
|---|---|---|---|---|---|---|---|---|
| Forecaster | 886 | 844 | 44% | $8,597.43 | $1,003.57 | +11.7% | 0.1745 | 0.1657 |
| Forecaster + agents' lean | 1392 | 1342 | 44% | $13,611.65 | -$846.65 | -6.2% | 0.1857 | 0.1651 |
| Sim candidate (unproven) | 25 | 23 | 4% | $242.26 | -$152.26 | -62.8% | 0.0569 | 0.0511 |

**Bar before any Kalshi demo test** (from [[2026-12-08 Forecast lab review]]): 1597 of 500 settled markets, 5 of 30 days, our Brier below Kalshi's, and a profit after fees. Even then, a demo test needs Mikey's yes.

Reading the numbers: Brier is the average squared gap between a forecast and what happened (lower is better). "Brier Kalshi" scores Kalshi's own mid price on the same bets, so it is the number to beat. Many markets share the same price move (one day's ladder all moves together), so a few hundred bets are far fewer independent tests than they look.

See also: [[Kalshi betting simulation]] · [[Forecast now]] · [[BTC and ETH forecaster]] · [[Kalshi crypto markets]] · [[Kalshi demo bot]] · [[Prediction market]] · [[Home]]
