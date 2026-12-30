---
type: research
updated: 2026-12-30
tags: [research, kalshi, forecasting]
---
# Kalshi betting simulation

*Rewritten by `bot/kalshi_sim.py` each time the simulation runs: hand edits here are lost.*

Replayed 83,446 settled Kalshi Bitcoin/Ether markets (7,195 settle times, 2026-10-10 to 2026-12-30) at Kalshi's real bid and ask, with fees. 1,560 betting rules were tried; each bets P$10 the first time it fires on a market. Rules were chosen on days before 2026-11-28 and judged on the days after, which they never saw.

## The answer

- **2 rule(s) passed** the bar (made money on the unseen days, 30+ bets over 10+ settle times, t-stat 2.0+). With this many rules tried, expect a few to pass by luck: they now bet on paper live, which is the real test.
- 171 of 933 rules with enough bets made money on the unseen days. Without fees, luck alone would give about half; the fee and spread push most rules below zero.
- Kalshi's own price vs our forecaster on every price snapshot (413,141): Brier 0.1071 for Kalshi, 0.1116 for the forecaster (lower is better).

| Rule | Chosen on (older days) | Judged on (newer days) |
|---|---|---|
| Our live 'Forecaster' bettor's rule | 20588 bets / 3973 settle times, 52% won, -10.1% return, t -6.93 | 11723 bets / 2220 settle times, 50% won, -8.4% return, t -4.19 |

## Best rules on the older days, and what they did next

| Rule | Older days | Newer days |
|---|---|---|
| buy NO when YES costs 85-95¢, 30h+, above+below | 103 bets / 14 settle times, 40% won, +240.6% return, t 2.89 | 18 bets / 7 settle times, 28% won, +96.4% return, t 1.08 |
| buy NO when YES costs 75-90¢, 30h+, above+below | 106 bets / 14 settle times, 48% won, +154.5% return, t 3.65 | 27 bets / 7 settle times, 41% won, +75.5% return, t 1.38 |
| buy YES when YES costs 2-10¢, 30h+, range | 123 bets / 14 settle times, 11% won, +98.3% return, t 2.66 | 38 bets / 6 settle times, 13% won, +106.2% return, t 2.93 |
| buy NO when YES costs 85-95¢, 12-30h, above+below | 465 bets / 94 settle times, 21% won, +93.2% return, t 2.12 | 253 bets / 56 settle times, 10% won, -11.9% return, t -0.36 |
| buy YES when YES costs 2-10¢, 30h+, above+below+range | 138 bets / 20 settle times, 10% won, +76.8% return, t 2.1 | 58 bets / 10 settle times, 21% won, +188.1% return, t 3.09 |
| buy NO when YES costs 85-95¢, 2-12h, above+below+range | 486 bets / 101 settle times, 15% won, +51.1% return, t 1.49 | 283 bets / 68 settle times, 9% won, -27.0% return, t -1.14 |
| buy NO when YES costs 85-95¢, 2-12h, above+below | 483 bets / 98 settle times, 15% won, +50.5% return, t 1.46 | 277 bets / 62 settle times, 8% won, -34.2% return, t -1.45 |
| buy NO when YES costs 75-90¢, 12-30h, above+below | 452 bets / 95 settle times, 26% won, +43.8% return, t 1.56 | 269 bets / 57 settle times, 20% won, -1.7% return, t -0.07 |
| follow a 1.0% move over 4h, 30h+, above+below, pays 5-95¢ | 102 bets / 14 settle times, 57% won, +42.8% return, t 1.55 | 45 bets / 9 settle times, 53% won, +30.6% return, t 1.09 |
| forecaster 50% + Kalshi 50%, edge 2¢, 12-30h, range, pays 15-85¢ | 52 bets / 37 settle times, 42% won, +37.7% return, t 1.88 | 18 bets / 11 settle times, 39% won, -10.5% return, t -0.37 |

## Rules that passed

| Rule | Older days | Newer days |
|---|---|---|
| buy YES when YES costs 2-10¢, 30h+, above+below+range | 138 bets / 20 settle times, 10% won, +76.8% return, t 2.1 | 58 bets / 10 settle times, 21% won, +188.1% return, t 3.09 |
| buy YES when YES costs 5-15¢, 30h+, above+below+range | 140 bets / 21 settle times, 9% won, +9.3% return, t 0.45 | 61 bets / 11 settle times, 23% won, +139.6% return, t 3.32 |

## Now betting on paper

- **Sim pick 1** (passed): buy YES when YES costs 2-10¢, 30h+, above+below+range. Shown with the other bettors in [[Kalshi paper bets]].
- **Sim pick 2** (passed): buy YES when YES costs 5-15¢, 30h+, above+below+range. Shown with the other bettors in [[Kalshi paper bets]].

## Caveats

- Prices are Kalshi's best bid/ask at the end of each hour (the first minutes for hourly markets), not every tick, and assume our P$10 would fill at that price.
- Bets on one settle time share one price move: a single big day can make a rule look good.
- Paper only. A rule that passes still needs the demo-bot bar in [[Kalshi demo bot]] and Mikey's yes.

Related: [[Kalshi paper bets]] · [[Kalshi crypto markets]] · [[BTC and ETH forecaster]] · [[Forecast lab (Dec 2026)]] · [[Home]]
