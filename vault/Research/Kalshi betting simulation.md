---
type: research
updated: 2026-12-16
tags: [research, kalshi, forecasting]
---
# Kalshi betting simulation

*Rewritten by `bot/kalshi_sim.py` each time the simulation runs: hand edits here are lost.*

Replayed 71,518 settled Kalshi Bitcoin/Ether markets (6,103 settle times, 2026-10-10 to 2026-12-16) at Kalshi's real bid and ask, with fees. 1,560 betting rules were tried; each bets P$10 the first time it fires on a market. Rules were chosen on days before 2026-11-19 and judged on the days after, which they never saw.

## The answer

- **No rule passed the bar.** Nothing made money reliably on the unseen days once fees and the spread were paid.
- 128 of 989 rules with enough bets made money on the unseen days. Without fees, luck alone would give about half; the fee and spread push most rules below zero.
- Kalshi's own price vs our forecaster on every price snapshot (352,289): Brier 0.1074 for Kalshi, 0.1122 for the forecaster (lower is better).

| Rule | Chosen on (older days) | Judged on (newer days) |
|---|---|---|
| Our live 'Forecaster' bettor's rule | 16491 bets / 3275 settle times, 52% won, -9.7% return, t -6.14 | 11194 bets / 1955 settle times, 51% won, -10.4% return, t -4.97 |

## Best rules on the older days, and what they did next

| Rule | Older days | Newer days |
|---|---|---|
| buy NO when YES costs 85-95¢, 30h+, above+below | 78 bets / 10 settle times, 41% won, +210.1% return, t 2.59 | 39 bets / 8 settle times, 36% won, +270.0% return, t 1.6 |
| buy NO when YES costs 75-90¢, 30h+, above+below | 77 bets / 10 settle times, 49% won, +144.8% return, t 2.91 | 48 bets / 8 settle times, 48% won, +159.5% return, t 2.66 |
| buy NO when YES costs 85-95¢, 12-30h, above+below | 387 bets / 77 settle times, 22% won, +103.8% return, t 2.04 | 238 bets / 49 settle times, 15% won, +36.9% return, t 0.91 |
| buy YES when YES costs 2-10¢, 30h+, range | 94 bets / 10 settle times, 11% won, +58.0% return, t 2.14 | 44 bets / 7 settle times, 14% won, +200.3% return, t 2.3 |
| buy NO when YES costs 75-90¢, 12-30h, above+below | 368 bets / 78 settle times, 28% won, +52.1% return, t 1.59 | 256 bets / 49 settle times, 25% won, +23.9% return, t 0.81 |
| buy NO when YES costs 85-95¢, 2-12h, above+below+range | 390 bets / 82 settle times, 15% won, +50.4% return, t 1.27 | 276 bets / 58 settle times, 13% won, +8.1% return, t 0.24 |
| buy NO when YES costs 85-95¢, 2-12h, above+below | 388 bets / 80 settle times, 15% won, +49.3% return, t 1.24 | 272 bets / 54 settle times, 12% won, +4.2% return, t 0.12 |
| buy YES when YES costs 2-10¢, 30h+, above+below+range | 107 bets / 15 settle times, 9% won, +38.8% return, t 1.4 | 47 bets / 8 settle times, 15% won, +247.6% return, t 2.86 |
| forecaster 50% + Kalshi 50%, edge 4¢, 12-30h, above+below+range, pays 15-85¢, YES only | 77 bets / 34 settle times, 79% won, +33.9% return, t 2.7 | 74 bets / 16 settle times, 47% won, -14.1% return, t -0.58 |
| forecaster, edge 6¢, 12-30h, range, pays 5-95¢, YES only | 60 bets / 35 settle times, 28% won, +33.4% return, t 1.58 | 21 bets / 13 settle times, 33% won, +18.7% return, t 0.62 |

## Now betting on paper

- **Sim candidate** (unproven): buy NO when YES costs 85-95¢, 12-30h, above+below. Shown with the other bettors in [[Kalshi paper bets]].

## Caveats

- Prices are Kalshi's best bid/ask at the end of each hour (the first minutes for hourly markets), not every tick, and assume our P$10 would fill at that price.
- Bets on one settle time share one price move: a single big day can make a rule look good.
- Paper only. A rule that passes still needs the demo-bot bar in [[Kalshi demo bot]] and Mikey's yes.

Related: [[Kalshi paper bets]] · [[Kalshi crypto markets]] · [[BTC and ETH forecaster]] · [[Forecast lab (Dec 2026)]] · [[Home]]
