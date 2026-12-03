---
type: database
tags: [database]
---
# Trade database

**1,243,118 simulated trades** (1,239,956 finished), 2010-07-18 to 2026-12-02, on 31 coins: AAVE, ADA, ALGO, ATOM, AVAX, BCH, BNB, [[BTC]], DASH, DOGE, DOT, EOS, ETC, [[ETH]], ETH/BTC, FIL, HBAR, ICP, LINK, LTC, NEAR, NEO, SOL, TRX, UNI, VET, XLM, XMR, XRP, XTZ, ZEC.

Every one of the 20 agents was replayed with every setting it can choose (206 in all), each with four add-ons (none, only above the [[200-day moving average]], [[Volatility targeting|volatility sizing]], both), on every coin where its rule makes sense. One row per position: agent, coin, settings, add-on, entry and exit date, days held, return after costs, and the market at entry (distance from the [[50-day moving average]], [[Volatility]], drop from the [[All-time high]], [[Momentum]], [[Market regime]]).

It's too big for notes (Obsidian would choke on a million files), so it lives in `data/tradedb/` as compressed Parquet files (17 MB). Summaries are here and in each agent's note; [[Agents.base]] is a sortable table of the agents.

## Win rates by situation
Each cell is the share of that agent's trades that made money. "Bull / bear" uses [[Bull and bear markets]], labelled with hindsight, so it describes the past but can't be traded directly.

| Agent | Trades | Won | Median trade | Bull / bear | Calm / wild | Far above / far below 50-day |
|---|---|---|---|---|---|---|
| [[Moving-average filter agent\|Moving-average filter]] | 179,402 | 23% | -2% | 33% / 13% | 30% / 22% | 24% / 21% |
| [[Moving-average crossover agent\|Moving-average crossover]] | 99,642 | 29% | -3% | 42% / 11% | 38% / 27% | 30% / 21% |
| [[Donchian breakout agent\|Donchian breakout]] | 79,196 | 39% | -2% | 48% / 18% | 45% / 39% | 40% / 28% |
| [[Time-series momentum agent\|Time-series momentum]] | 110,842 | 29% | -2% | 38% / 20% | 35% / 28% | 29% / 29% |
| [[Multi-length trend vote agent\|Multi-length trend vote]] | 100,596 | 15% | -1% | 27% / 6% | 22% / 14% | 20% / 11% |
| [[MACD agent\|MACD]] | 53,130 | 33% | -2% | 46% / 19% | 41% / 32% | 34% / 32% |
| [[Adaptive moving average (KAMA) agent\|Adaptive moving average (KAMA)]] | 128,928 | 22% | -2% | 32% / 10% | 29% / 21% | 24% / 18% |
| [[RSI dip-buying in uptrends agent\|RSI dip-buying in uptrends]] | 52,668 | 55% | +1% | 69% / 38% | 60% / 54% | 63% / 40% |
| [[Bollinger band reversion agent\|Bollinger band reversion]] | 37,890 | 55% | +1% | 74% / 46% | 63% / 54% | 62% / 52% |
| [[Buy after deep crashes agent\|Buy after deep crashes]] | 40,898 | 16% | -3% | 24% / 8% | 23% / 15% | 16% / 18% |
| [[Volatility targeting agent\|Volatility targeting]] | 17,076 | 16% | -1% | 25% / 5% | 26% / 14% | 18% / 10% |
| [[Low-volatility regime agent\|Low-volatility regime]] | 63,288 | 39% | -2% | 51% / 26% | 42% / 39% | 37% / 44% |
| [[Day-of-week agent\|Day-of-week]] | 195,411 | 46% | -0% | 55% / 38% | 48% / 46% | 48% / 46% |
| [[Halving cycle agent\|Halving cycle]] | 18,597 | 24% | -2% | 31% / 11% | 34% / 21% | 24% / 14% |
| [[Turn of the month agent\|Turn of the month]] | 47,804 | 48% | -0% | 60% / 35% | 50% / 49% | 54% / 48% |
| [[MVRV valuation bands agent\|MVRV valuation bands]] | 1,460 | 35% | -2% | 36% / 31% | 35% / 43% | 27% / 60% |
| [[Active-address momentum agent\|Active-address momentum]] | 1,790 | 47% | -0% | 57% / 21% | 49% / 49% | 53% / 44% |
| [[Hash-rate ribbon agent\|Hash-rate ribbon]] | 1,506 | 46% | -0% | 54% / 26% | 51% / 54% | 54% / 46% |
| [[Exchange net flows agent\|Exchange net flows]] | 3,398 | 53% | +0% | 57% / 37% | 49% / 58% | 65% / 56% |
| [[ETH-BTC rotation agent\|ETH-BTC rotation]] | 6,434 | 44% | -1% | 49% / 30% | 36% / 52% | 55% / 40% |

## Honest limits
- **Simulated, not real fills.** Daily closes plus era-based fees and slippage (0.6% a side before 2014, 0.3% to 2017, 0.15% after; alt-coins +0.05%). No order book, no outages.
- **[[Survivorship bias]].** The alt-coins are ones still big today. Coins that died aren't in here, so alt-coin results look better than reality.
- **Not independent.** Close settings make near-identical trades, so a million rows hold far fewer independent bets ([[Lesson - Few independent cases]]).
- **On-chain agents** only run on BTC up to 2026-05-23, when the free [[On-chain data]] stopped.

## Query it yourself
```python
import pandas as pd
df = pd.read_parquet("data/tradedb/macd.parquet")
df[(df.coin == "BTC") & (df.overlay == "vol40")].groupby("settings").ret.describe()
```

See also: [[Smarter agents]] · [[Agent leaderboard]] · [[Signal stats]]
