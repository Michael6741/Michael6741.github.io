---
type: rule
tags: [rules]
---
# How the bot learns

A trading bot doesn't get smarter by remembering more; it gets smarter by **testing** what it remembers. This vault is the memory, and the loop below is how memory turns into better trading without fooling ourselves.

## The loop
1. **Remember.** Every day the bot writes a note in `Journal/` (what it saw, what it did, why). Every trade gets a note in `Trades/`. Every hour it rebuilds [[Trade memory]]: completed rides, wins, whipsaws, fees, drawdown vs the backtest, and flags.
2. **Notice.** Flags in [[Trade memory]], patterns in [[Market data]] and [[Market now]], and your own thoughts go in the [[Ideas inbox]] (use the Idea template).
3. **Test.** In a review (ask Claude: "review the ideas inbox"), each idea is backtested with the same six tests used in the [[Strategy shootout (Dec 2026)]].
4. **Decide.** Write the result as a note in `Reviews/` and in a strategy note. Rejected ideas stay, so they aren't re-tried by accident.
5. **Change.** `bot/strategy.py` changes only if the idea clears the bar below.

## The bar to change the bot
An idea replaces or changes [[Twin Trend]] only if, on data it wasn't tuned on, it:
- beats Twin Trend on return per unit of risk, **and**
- has a smaller or equal worst drop, **and**
- still wins with triple costs, trading one day late, and nearby settings.

Concepts: [[Backtesting]] · [[Overfitting]] · [[Out-of-sample test]] · [[Paper trading]] · [[Lessons learned]] · [[Agent leaderboard]]

## Why the bot can't rewrite itself
Letting a bot change its own rules after every loss is the fastest way to curve-fit noise. A few weeks of live trades is far too little data to judge a strategy. So the bot's memory can only **pause** it ([[Controls]]) and **raise flags**; strategy changes go through a tested review.
