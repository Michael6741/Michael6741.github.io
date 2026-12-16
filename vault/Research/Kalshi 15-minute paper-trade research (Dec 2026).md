---
type: research
date: 2026-12-16
status: done
tags: [research, kalshi, bitcoin, ether, 15-minute]
---
# Kalshi 15-minute paper-trade research (Dec 2026)

**Question (Mikey, 2026-12-16):** "run a bunch of kalshi paper trade simulations to gather research on the 15 minute betting". The first round ([[Kalshi 15-minute simulations (Dec 2026)]]) only bought and held to the end. This round tests the other ways a trader could play these markets.

**Short answer:** none of the 228 new strategies (114 per coin) passed. In the "fair game" copy, 0 passed by luck too, so this is a clean "no". Selling early, using limit orders and chasing Kalshi's price moves all lost money after fees. The only idea that stays near break-even is still the late favourite, at between −1.5% and +0.9% per bet whichever way you slice it.

## Setup
- **Data:** the same minute-by-minute history (`data/kalshi/history15/`), Oct 31 to Dec 16, 2026, 4,301 windows per coin.
- **Test:** paper bets of P$10 at real Kalshi prices with Kalshi's fees. The oldest 60% of days pick the rules, the newest 40% judge them, with a bootstrap range.
- **Luck check:** each window's result is re-drawn from Kalshi's own minute-14 price, so every price is fair and nothing can truly win.
- Code: `bot/kalshi15_research.py`. Numbers: `results/kalshi15_research.json`.

## A. Selling early (take profit / stop loss), 64 variants per coin
- Buy the favourite or the underdog at minute 1, 3, 5 or 8, then sell back at Kalshi's bid at +5/+10/+20¢ or −10/−20¢, or hold to the end.
- **All variants lost.** Pooled test return was −8.0% ([[Bitcoin|BTC]]) and −7.9% (ETH) per bet.
- Taking profit raises the win rate (68–78% of trades "win") but loses more money. You pay the spread and a fee twice, and you give up the trades that would have paid the full $1.
- The best was simply holding the favourite bought at minute 5: −1.7% (BTC) and −0.4% (ETH). That's still a loss.

## B. Limit orders instead of paying the ask, 30 variants per coin
- Offer to buy at the current bid and wait. It counts as filled only if a later ask trades below our price. The cautious maker fee is 0.0175 × C × P × (1 − P).
- **Worst family of all: −29% (BTC) and −30% (ETH) per bet.**
- The reason is adverse selection. Your order only fills when the price moves against you, so a filled order is already on the losing side. Example: orders around 50¢ won only 36% of the time once filled, when a fair price would win about half.
- Lesson: [[Lesson - A limit order fills when you are wrong]].

## C. Following or fading Kalshi's own price moves, 20 variants per coin
- If YES moved 10¢+ or 20¢+ over 2 minutes, buy the side that rose ("follow") or the other side ("fade").
- **None passed.** Pooled test return was −8.0% (BTC) and −9.3% (ETH).
- "Follow a 20¢+ move over minutes 1–3" made +4% in the test half on both coins but lost 4–6% in the training half. That's noise.

## D. When does the late favourite work best?
This is the idea that came closest in round 1: buy the side priced 90–99.5¢ at minutes 10–12. Here it's sliced by time and market mood, using all the history (about 5,500 bets per coin):

| Slice | BTC return per bet | ETH return per bet |
|---|---|---|
| US day (13–21 UTC) | −0.24% | +0.53% |
| US evening (21–01 UTC) | −1.47% | −0.30% |
| Night / Asia (01–13 UTC) | +0.56% | +0.69% |
| Calm markets (lowest third of volatility) | −0.43% | +0.29% |
| Wild markets (highest third) | +0.21% | +0.87% |
| Weekdays / weekends | −0.30% / +0.54% | +0.25% / +0.93% |

Everything is within about ±1.5% of zero. Nights and weekends lean slightly positive on both coins, but the gaps are smaller than the noise, so they're worth watching, not acting on.

## E. Bankroll: 1,000 simulated months per active rule
Each simulated month resamples a rule's test-period bets at its real pace (200–575 bets a month).

**Important:** these rules were chosen because they did well in that same period, so these numbers are a best case, not a forecast. The forward picks in [[Kalshi 15-minute learning log]] are the honest score.

| Rule (coin) | Median month | Bad month (5%) | Chance of a losing month |
|---|---|---|---|
| 92–97¢ after 12 min (BTC) | −P$29 | −P$112 | 75% |
| 97–99.5¢ after 11 min (BTC) | +P$12 | −P$36 | 32% |
| 25–40¢ after 11 min (BTC) | +P$791 | +P$264 | 1% (a selection fluke: it lost both of its first live picks and its near-copies lose) |
| 92–97¢ after 12 min (ETH) | +P$94 | +P$35 | 1% |
| 97–99.5¢ after 11 min (ETH) | +P$65 | +P$37 | 0.1% |
| 85–92¢ after 7 min (ETH) | +P$203 | +P$102 | 0.1% |
| 99–99.5¢ after 12 min (ETH) | +P$14 | +P$14 | 0% |

The same 92–97¢ rule is a likely loser on BTC and a likely winner on ETH. That shows how much these results depend on the sample.

## What it means
- On these markets, every simple way to trade — buy and hold, sell early, use limit orders, follow or fade moves — loses after fees, except the late favourite, which is roughly break-even.
- Kalshi's 15-minute prices are fair and fast, so a profit would have to come from information Kalshi's traders don't have. We don't have any.
- The learning loop keeps testing the late-favourite rules on new windows. Nothing here changes that plan or the bar: 300+ forward picks, profit after fees, cautious range above zero, then Mikey decides.

Related: [[Kalshi 15-minute simulations (Dec 2026)]] · [[Lesson - Kalshi's 15-minute prices beat our model]] · [[Lesson - Near-copies of a rule are one piece of evidence]]
