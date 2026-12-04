---
type: rule
tags: [rules]
---
# Limits

Hard rules. Changing one is a decision for Mikey, not the bot.

- **Paper money only.** This repo has no exchange keys and can't place real orders.
- **This repo and vault are public.** Anyone can read these notes on GitHub and at michael6741.github.io/vault/. Never write keys, passwords, account numbers, balances of real accounts or anything personal here.
- **No [[Leverage]], no shorting.** Worst case is holding cash.
- **Crypto: [[Bitcoin|BTC]] and ETH only** until a review says otherwise.
- **Stocks: S&P 500 members and listed ETFs only**, long only, paper only. What the Alpaca paper account holds changes only through the quarterly review in [[How the stock side learns]], and the stock part of that account is capped (STOCK_CAPITAL_USD in the private repo).
- **Memory can pause the bot or flag things, never change its strategy.** See [[How the bot learns]].
- **Crypto: one decision per daily close**, made just after 00:00 UTC. Trading a day late cut returns from 21% to 13% in testing.
- Going live, if ever: a separate private repo, a trade-only key with withdrawals off, small size first. See [[Going live (broker research)]].
