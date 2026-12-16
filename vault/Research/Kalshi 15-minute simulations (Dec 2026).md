---
type: research
date: 2026-12-15
status: done
tags: [research, kalshi, bitcoin, ether, 15-minute]
---
# Kalshi 15-minute simulations (Dec 2026)

**Question (Mikey, 2026-12-15):** once we have Kalshi's live 15-minute numbers, run many simulations: can any simple rule make money on Kalshi's 15-minute [[Bitcoin]] and Ether up/down markets after fees?

**Short answer: no.** Of 344 rules, 3 passed every test, and about 3 would pass by pure luck in a game that can't be beaten. Kalshi's own prices predicted the outcome better than our volatility model at every minute of the window. A few late "buy the near-certain favourite" rules came out just above zero. They now run as a paper forward test ([[Kalshi 15-minute learning log]]) and are not trusted yet.

## The market
- Series KXBTC15M and KXETH15M: one market per coin every 15 minutes (:00, :15, :30, :45).
- **Target price** (the over/under line): the average of CF Benchmarks' real-time index over the 60 seconds before the window opens. YES ("up") wins if the same 60-second average just before the close is at least the target.
- Busy markets: typical gap between bid and ask is **1¢**. Kalshi's fee is 7% × price × (1 − price), which is 1.75¢ per contract at 50¢.
- Typical (median) window move: about **0.14%** for BTC and **0.15%** for ETH.

## Data
- `bot/kalshi15_history.py` downloaded every settled window from 2026-10-31 to 2026-12-15: 4,272 BTC and 4,274 ETH windows. For each window it saved, every minute, Kalshi's YES bid/ask, volume, and Coinbase's price (`data/kalshi/history15/`).
- The hourly bot keeps adding new windows.
- This was a falling market: BTC went from about $59k to $45k. Only 47.8% of BTC windows and 48.4% of ETH windows ended up. A window repeated the previous window's direction 49% of the time, so it's a coin flip.

## How it was tested (`bot/kalshi15_sim.py`)
- Each bet is P$10 at Kalshi's real **ask** at the end of minute *m* (1–14), plus the fee. Only information visible at that minute is used.
- **Train/test split:** the oldest 60% of days (Oct 31–Nov 26) pick the rules, and the newest 40% (Nov 27–Dec 15) is the exam. To pass, a rule must:
  - make money in both halves,
  - make 100+ test bets,
  - stay above zero at the cautious end of a 95% bootstrap range.
- **Luck check:** the same 344 rules were run 5 times in a simulated world where Kalshi's prices are exactly right and there is no fee, so nothing can truly win. On average 2.0 rules (BTC) and 1.2 rules (ETH) still "passed" there.
- **Rule families:**
  - buy whichever side is priced in a band (3–10¢ up to 97–99.5¢) at minute *m*
  - our volatility model beats Kalshi's ask by 2/5/10¢
  - momentum and reversal on the last window
  - follow or fade the price once it's well over or under the target
  - always YES, always NO

## Results
| Family (test half, all rules pooled) | BTC return per bet | ETH return per bet |
|---|---|---|
| Price bands (favourites and long shots) | −6.0% | −8.0% |
| Our volatility model vs Kalshi | −5.6% | −29.2% |
| Follow the price | −1.4% | −0.3% |
| Fade the price | −15.6% | −22.0% |
| Momentum / reversal (last window) | −4.2% / −5.7% | −2.9% / −7.4% |
| Always YES / always NO | −6.1% / −5.1% | −9.7% / −1.8% |

**Kalshi's prices beat our model at every minute** (Brier score, lower is better):

| Minute | 1 | 5 | 10 | 13 |
|---|---|---|---|---|
| BTC: Kalshi / our model | 0.234 / 0.236 | 0.194 / 0.196 | 0.130 / 0.134 | 0.067 / 0.078 |
| ETH: Kalshi / our model | 0.233 / 0.237 | 0.188 / 0.194 | 0.121 / 0.129 | 0.062 / 0.077 |

Kalshi's prices are **well calibrated**. At minute 5, a 30–40¢ price won 35% (BTC) and 32% (ETH) of the time. Late in the window the gap grows. Kalshi likely tracks the exact CF Benchmarks index and the 60-second averaging, while we only see Coinbase.

**The 3 rules that passed:**
- *BTC: buy the side priced 25–40¢ at minute 11.* Test +17% per bet, train +3%. This is a fluke: the same rule at minutes 9, 12 and 13 lost 8–19%, and on ETH it lost 13%.
- *ETH: buy the side priced 92–97¢ at minute 12.* Test +2.3%, train +0.05%. On BTC it was −0.9%.
- *ETH: buy the side priced 97–99.5¢ at minute 11.* Test +1.1%, train +0.5%. On BTC it was +0.2%.

The two favourite rules match what the [[Prediction markets study (Dec 2026)]] found: the near-certain side is very slightly underpriced. The edge is about the size of the fee, and one loss (about −P$10) wipes out 30–100 wins.

**Biggest losers:** buying long shots (3–25¢), fading the price, and acting on our model late in the window. These lost 36–68% per bet.

## What it means
- You can't beat 15-minute Bitcoin/Ether markets by guessing direction, by momentum, or with a volatility model built on Coinbase prices. Kalshi's market is faster and better informed than our model.
- The only thing that didn't lose was buying the side that is already almost certain, late in the window. Its profit is too small to trust and might not survive a real order queue. It goes to a paper forward test on new windows only.
- Live tracking (target price, YES/NO prices, results) is on the home page's 15-minute panel. It is live inside the desktop app.

## The bot learns (added 2026-12-16, Mikey: "adapt over time by changing or adding rules and remember how the bot predicted")
`bot/kalshi15_learn.py` (hourly step, paper only) turns this study into a loop:
- **Memory:** every pick the active rules make on new windows is written to `data/kalshi/picks15.csv` with its price and result; each rule keeps a running score. Rules only pick in windows after they were switched on.
- **Retire:** a rule is switched off after 100 picks with a loss after fees, or 300 picks without a clear edge.
- **Weekly re-test:** the whole simulation re-runs on all history so far, plus new "neighbour" rules around each active rule (a minute earlier/later, price bands shifted 2c). Up to 2 new price-band rules per coin switch on, only if more rules passed than luck alone gives, and only if they don't overlap a rule already on.
- **Log:** every switch-on, retirement and weekly result goes into [[Kalshi 15-minute learning log]] and `data/kalshi/rules15.json`; the website's "Bot's pick" box uses whatever rules are on.

**First re-test (2026-12-16, 4,301 windows per coin, 350+ rules):**
- BTC: 2 rules passed vs 4.4 expected by luck, so nothing new was switched on. The two were near-copies of the already-active "underdog at minute 11" rule, which has lost both of its first 2 forward picks (−P$20.56).
- ETH: 9 rules passed vs 2.6 by luck. But 8 of the 9 are variations of one idea (buy the 92-99.5c favourite at minutes 10-12), so this is one piece of evidence, not nine. Switched on: "85-92c after 7 minutes" (test +4.4% per bet) and "99-99.5c after 12 minutes" (+0.7%).
- First forward picks (Dec 16 overnight): the late-favourite rules won 12 of 12 for +P$4.01 in total; the BTC underdog rule lost 2 of 2. Far too few picks to mean anything yet.

## Next
- Let the loop run. Bar before anything beyond paper: 300+ forward picks, profit after fees, cautious range above zero, then Mikey decides. No Kalshi account or orders.

Code: `bot/kalshi15_history.py`, `bot/kalshi15_sim.py`, `bot/kalshi15_learn.py` · Numbers: `results/kalshi15_sim.json` · Review: [[2026-12-15 Kalshi 15-minute review]] · Lesson: [[Lesson - Kalshi's 15-minute prices beat our model]]
