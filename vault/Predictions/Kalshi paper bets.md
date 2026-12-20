---
type: forecast
updated: 2026-12-20T10:33:43+00:00
tags: [kalshi, paper]
---
# Kalshi paper bets

*Rewritten every hour by `bot/kalshi_bets.py`: hand edits here are lost.*

Our forecasters' **paper** bets against Kalshi's real prices for Bitcoin and Ether. No account, no money: each bet is written down at the price Kalshi was really showing (the ask, plus Kalshi's fee) and settled from Kalshi's own result. A winning contract pays $1. Bets are P$10 each. The forecaster bettors bet only when their chance beats the price plus the fee by at least 3 cents; the "Sim" bettors follow rules picked by the [[Kalshi betting simulation]] on Kalshi's past markets.

- Last run 2026-12-20T10:33 UTC on GitHub Actions 1000003349: looked at 64 markets, placed 12 bets, settled 16.

| Bettor | Bets | Settled | Hit rate | Staked | Profit | Return | Brier ours | Brier Kalshi |
|---|---|---|---|---|---|---|---|---|
| Forecaster | 692 | 665 | 44% | $6,774.65 | $1,046.35 | +15.4% | 0.1785 | 0.1675 |
| Forecaster + agents' lean | 1091 | 1049 | 43% | $10,637.24 | -$1,029.24 | -9.7% | 0.1904 | 0.1656 |
| Sim candidate (unproven) | 23 | 20 | 5% | $210.66 | -$120.66 | -57.3% | 0.0623 | 0.0561 |

**Bar before any Kalshi demo test** (from [[2026-12-08 Forecast lab review]]): 1251 of 500 settled markets, 4 of 30 days, our Brier below Kalshi's, and a profit after fees. Even then, a demo test needs Mikey's yes.

Reading the numbers: Brier is the average squared gap between a forecast and what happened (lower is better). "Brier Kalshi" scores Kalshi's own mid price on the same bets, so it is the number to beat. Many markets share the same price move (one day's ladder all moves together), so a few hundred bets are far fewer independent tests than they look.

See also: [[Kalshi betting simulation]] · [[Forecast now]] · [[BTC and ETH forecaster]] · [[Kalshi crypto markets]] · [[Kalshi demo bot]] · [[Prediction market]] · [[Home]]
