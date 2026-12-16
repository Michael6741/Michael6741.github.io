---
type: index
---
# Twin Trend bot: brain

This vault is the bot's memory. The bot writes to it every hour; you write ideas into it; reviews turn ideas into tested decisions.

## Start here
- [[Trade memory]]: live scoreboard, completed trades, lessons and flags (written by the bot)
- [[Twin Trend]]: the strategy the bot trades and why
- [[Market now]]: [[Bitcoin|BTC]] and ETH today against 16 years of history, and what happened after similar markets
- [[Market data]]: bull and bear markets, crashes, volatility, signal stats, halvings
- [[Ideas inbox]]: things to test next
- [[Forecasting BTC and ETH]]: what predicts Bitcoin and Ether over the next hour, day and week (direction: a coin flip; size of the move: predictable), the [[BTC and ETH forecaster]] and its odds every hour in [[Forecast now]], next to Kalshi's real prices
- [[Kalshi betting simulation]]: 1,560 betting rules replayed on Kalshi's past Bitcoin/Ether markets at real prices and fees; which would have won (re-run weekly)
- [[Kalshi paper bets]]: the forecasters' paper bets at Kalshi's real Bitcoin and Ether prices, settled from Kalshi's results (no account, no money)
- [[Prediction markets study (Dec 2026)]]: 36,000 past Kalshi markets in every category plus Polymarket, the research papers, and 5,208 betting rules tested with fees: long shots lose, a few favourite-buying rules pass; they bet on paper in [[Prediction-market paper bets]]
- [[Kalshi 15-minute simulations (Dec 2026)]]: 344 betting rules on Kalshi's 15-minute Bitcoin/Ether up/down markets, minute by minute at real prices and fees: nothing beat luck, Kalshi's prices beat our model; the bot keeps learning (picks remembered, losers retired, weekly re-test adds rules) in the [[Kalshi 15-minute learning log]], results log in [[Kalshi 15-minute windows]]
- [[Kalshi 15-minute paper-trade research (Dec 2026)]]: 228 more 15-minute strategies (selling early, limit orders, following Kalshi's price moves) plus time-of-day and bankroll simulations: all lose after fees; limit orders worst (they fill when you're wrong); the late favourite stays near break-even
- [[Kalshi research campaign (Dec 2026)]]: thousands more 15-minute and hourly Kalshi simulations on 280 days of history: nothing beats luck; the closest thing to profit is a 90¢+ favourite mid-window (about +0.3–0.6% a bet); long shots lose everywhere
- [[Prediction market]]: every agent bets play money on yes/no questions (Bitcoin, stocks, VIX, rates, jobs); who forecasts best, settled from real data every hour
- [[Feed]]: the research crawler, every hour: crypto and stock headlines, Fed and SEC releases, [[Company filings]], [[Economy now]] and new [[Research papers]]
- [[How the bot learns]] and [[Limits]]: the rules
- [[Controls]]: pause switch

- [[Trade database]]: 1.24 million simulated trades from all 20 agents on 31 coins since 2010, and [[Smarter agents]]: what they learned from it
- [[Team agents]]: team vote, market mood switch, conviction sizing, [[Funding rates]] and [[Fear and Greed index]] agents, and a daily vs 4-hour test. None beat [[Twin Trend]].
- [[Agent leaderboard]]: all 20 tested methods running as paper-trading agents
- [[Simulation lab (Dec 2026)]]: 4,423 rules run through 1,600 simulated market histories (recessions, inflation, crashes, bubbles); what survived, and why picking on real history alone fails
- [[Concepts]], [[Market events]], [[Lessons learned]]: the brain's building blocks

## Folders
- `Journal/` one note per daily close, written by the bot
- `Trades/` one note per paper trade, written by the bot
- `Memory/` the bot's running summary
- `Strategies/` every method tested, with results and why it passed or failed (`Shootout/` has the 20)
- `Market/` market history and today's context, rebuilt by the bot
- `Research/` the big studies: [[Original backtest (Dec 2026)]], [[Strategy shootout (Dec 2026)]], [[Ideas inbox review (Dec 2026)]], [[Short-term trading test (Dec 2026)]], [[Beat the S&P 500 study (Dec 2026)]], [[Simulation lab (Dec 2026)]], [[Forecast lab (Dec 2026)]]
- `Reviews/` decisions, newest last
- `Ideas/` your inbox
- `Database/` the trade database summary, the smarter-agents results and a sortable agents table (Agents.base)
- `Agents/` one memory note per agent, written by the bot
- `Predictions/` the prediction market and [[Forecast now]], [[Kalshi paper bets]] and [[Prediction-market paper bets]], [[Kalshi 15-minute windows]] and [[Kalshi 15-minute learning log]], rewritten hourly by `bot/predict.py`, `bot/forecast_live.py`, `bot/kalshi_bets.py`, `bot/pm_bets.py`, `bot/kalshi15.py` and `bot/kalshi15_learn.py`
- `Forecasting/` concepts for short-term forecasting (hand-written)
- `Concepts/`, `Events/`, `Lessons/` small linked notes
- `Templates/` Idea and Review templates

Tip: open the Graph view (left sidebar) to see how strategies, trades and days link up.

Dashboard: https://michael6741.github.io

<!-- web -->
## The big web
- [[Coins]]: all 30 coins, their history and how every agent did on each
- [[Years]] and their months: what happened, which coins and agents won
- [[Market cycles]]: every BTC bull and bear market since 2010
- [[Market events]]: hacks, crashes, bans, ETFs, halvings
- [[Findings]]: what the trade database says per agent, mood and coin
- [[Indicators]], [[Risks]], [[Who's who]], [[Data sources]]

<!-- stocks -->
## Stocks
- [[Stock brain]]: 13 stock agents on 20 years of S&P 500 data, the quarterly champion review, and what the Alpaca paper account holds
- [[How the stock side learns]] · [[Stock leaderboard]] · [[Stock reviews]] · [[Stock years]] · [[Testing the learning rule]]
<!-- /stocks -->

<!-- stockweb -->
## Stock market web
- [[Stock market web]]: sectors, 50 big companies, US market events since 2006, S&P 500 bull and bear markets, the Fed, rates and recessions, and findings from 20 years of prices
- [[Strategy concepts]] · [[Trade patterns]] · [[Stock findings]]
<!-- /stockweb -->
