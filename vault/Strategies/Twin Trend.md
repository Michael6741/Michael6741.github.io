---
type: strategy
family: "Trend"
status: "live"
settings: '{"sma": 50, "target_vol": 0.40, "tilt": "75/25 by ETH/BTC vs 50d avg", "band": 0.10}'
cagr_2022_2026: 0.206
max_drawdown: -0.28
tested: 2026-12-03
code: "bot/strategy.py"
tags: [strategy, live]
---
# Twin Trend (the bot's strategy)

What the paper bot trades, decided once a day at the 00:00 UTC close.

1. **Trend filter.** Hold [[Bitcoin|BTC]] or ETH only while its price is above its 50-day average.
2. **Risk budget.** Size each coin to about 40%/yr volatility. Calm market, up to fully invested; wild market, smaller. No leverage.
3. **Strength tilt.** If ETH/BTC is above its 50-day average, split 75/25 toward ETH, otherwise 75/25 toward BTC.
4. **Fee guard.** Trade only when the target moved more than 10% in total. The rest sits in cash.

## Why it was picked
From the [[Original backtest (Dec 2026)]]:
- Test period 2022 to 2026 (not used to design it): about 21%/yr with a worst drop of 28%, while Bitcoin made about 5%/yr and fell 67%.
- 2015 to 2026: 54%/yr vs Bitcoin's 61%. It lags in bull runs; that's the price of the crash protection.
- Walk-forward (re-tuned each year on past data only): 17%/yr.
- Stress tests: double costs 16%/yr; trading **one day late 13%/yr** with a 36% worst drop. Timing matters.

From the [[Strategy shootout (Dec 2026)]], it beat all 20 methods and [[Consensus Trend]] on almost every number:
- 2011 to 2026 with the 50-day setting: 81%/yr, Sharpe 2.08, worst drop -37%
- Lost the least in 4 of 6 named crashes, and was up 12% in the current one.
- Honest caveat: on raw return, simply holding Bitcoin beat every method. The edge is surviving crashes.

## Live record
The bot keeps its own record: [[Trade memory]] (scoreboard, rides, flags), one note per day in `Journal/`, one per trade in `Trades/`.

## Concepts
[[Trend following]] · [[50-day moving average]] · [[Volatility targeting]] · [[Position sizing]] · [[Strength tilt]] · [[ETH-BTC ratio]] · [[Fee guard]] · [[Rebalancing]] · [[Daily close]] · [[Cash as a position]] · [[Risk management]] · [[Execution delay]]

Add-ons tested since (Dec 2026): faster exits, a halving-cycle filter, MVRV and similar-day votes, see [[Ideas inbox review (Dec 2026)]]. Only the halving filter cleared the bar; it now runs as a live test, [[Twin Trend + halving filter agent]] ([[2026-12-03 Ideas inbox review]]).

Lessons: [[Lesson - Trend following works in crypto]] · [[Lesson - Timing matters]] · [[Lesson - Simpler beat fancier]] · [[Lesson - Holding wins on return, not on risk]]

Agents: [[Agent leaderboard]]

## Known weak spots
- Lags hard in fast bull runs like the [[2017 bubble]] (2017: +222% vs Bitcoin +1,369%).
- Choppy, sideways markets cause whipsaws around the 50-day average.
- Only BTC and ETH. Alt-coins were tested and rejected: [[Alt-coin momentum rotation]].
