---
type: forecast
updated: 2026-12-24T00:33:56+00:00
tags: [kalshi, paper]
---
# Kalshi paper bets

*Rewritten every hour by `bot/kalshi_bets.py`: hand edits here are lost.*

Our forecasters' **paper** bets against Kalshi's real prices for Bitcoin and Ether. No account, no money: each bet is written down at the price Kalshi was really showing (the ask, plus Kalshi's fee) and settled from Kalshi's own result. A winning contract pays $1. Bets are P$10 each. The forecaster bettors bet only when their chance beats the price plus the fee by at least 3 cents; the "Sim" bettors follow rules picked by the [[Kalshi betting simulation]] on Kalshi's past markets.

- Last run 2026-12-24T00:33 UTC on GitHub Actions 1000004091: looked at 64 markets, placed 7 bets, settled 20.

| Bettor | Bets | Settled | Hit rate | Staked | Profit | Return | Brier ours | Brier Kalshi |
|---|---|---|---|---|---|---|---|---|
| Forecaster | 1330 | 1302 | 43% | $13,263.21 | $626.79 | +4.7% | 0.1663 | 0.1601 |
| Forecaster + agents' lean | 2059 | 2017 | 43% | $20,462.46 | -$1,973.46 | -9.6% | 0.1841 | 0.164 |
| Sim candidate (unproven) | 29 | 29 | 3% | $305.68 | -$215.68 | -70.6% | 0.0465 | 0.0427 |
| Sim pick 1 (passed) | 18 | 0 | – | $0.00 | $0.00 | – | – | – |

**Bar before any Kalshi demo test** (from [[2026-12-08 Forecast lab review]]): 2367 of 500 settled markets, 7 of 30 days, our Brier below Kalshi's, and a profit after fees. Even then, a demo test needs Mikey's yes.

Reading the numbers: Brier is the average squared gap between a forecast and what happened (lower is better). "Brier Kalshi" scores Kalshi's own mid price on the same bets, so it is the number to beat. Many markets share the same price move (one day's ladder all moves together), so a few hundred bets are far fewer independent tests than they look.

See also: [[Kalshi betting simulation]] · [[Forecast now]] · [[BTC and ETH forecaster]] · [[Kalshi crypto markets]] · [[Kalshi demo bot]] · [[Prediction market]] · [[Home]]
