---
type: review
date: 2026-12-15
decision: "No 15-minute rule beat luck; three marginal rules go to an hourly paper forward test; live Kalshi tracking on the site, read only"
tags: [review, kalshi, 15-minute]
---
# 2026-12-15 Kalshi 15-minute review

**Question:** can a simple rule make money on Kalshi's 15-minute BTC/ETH up/down markets after fees?

**Tested:** 344 rules on 8,546 windows (Oct 31 to Dec 15, 2026). Each bet was placed at Kalshi's real ask, minute by minute, with the fee included. The oldest 60% of days picked the rules and the newest 40% judged them, with a luck check on top. Full write-up: [[Kalshi 15-minute simulations (Dec 2026)]].

**Result:**
- 3 rules passed. About 3 would pass by luck alone.
- Every rule family lost money overall.
- Kalshi's prices beat our volatility model at every minute.
- The only thing slightly above zero was buying the 92–99¢ favourite at minutes 11–12, with a profit about the size of the fee.

**Decision:**
- The 3 rules are paper-followed on new windows only ([[Kalshi 15-minute learning log]], hourly).
- The home page's 15-minute panel shows Kalshi's target and prices, live in the desktop app.
- No Kalshi account, key or order. [[Twin Trend]] unchanged.

**Bar before anything beyond paper:**
- 300+ forward bets
- profitable after fees
- cautious range above zero
- then Mikey decides. Demo trading also needs [[Kalshi demo bot]]'s bar.

Lesson: [[Lesson - Kalshi's 15-minute prices beat our model]]

**Update 2026-12-16 (Mikey: make it adapt and remember):** the fixed rules became a learning loop ([[Kalshi 15-minute learning log]], `bot/kalshi15_learn.py`). It remembers every pick and its result. It retires a rule after 100 losing picks, or after 300 picks with no clear edge. Each week it re-tests everything plus new neighbouring rules, and switches on up to 2 per coin, but only in a week when more rules passed than luck alone gives. The first re-test switched on 2 ETH rules and nothing for [[Bitcoin|BTC]]. Still paper only, with the same bar.
Lesson: [[Lesson - Near-copies of a rule are one piece of evidence]]

**Update 2026-12-16 (more paper-trade research):** 228 more strategies were tested: selling early, limit orders, and following or fading Kalshi's price moves ([[Kalshi 15-minute paper-trade research (Dec 2026)]]). 0 passed, and 0 passed by luck. Nothing changes: the learning loop keeps testing the late-favourite rules on new windows, paper only.

**Update 2026-12-16 (research campaign, 280 days):** [[Kalshi research campaign (Dec 2026)]] re-ran everything on all of Kalshi's 15-minute history (Mar–Dec 2026, about 26,450 windows per coin). Nothing beats luck. The closest thing to profit is buying a 92¢+ favourite at minutes 4–10 (+0.27% BTC, +0.45% ETH a bet). The seed rule "92–97¢ at minute 12" is about −0.5%; "97–99.5¢ at minute 11" about +0.4%.
**Decision:** no change to the live paper loop by hand; its weekly re-test now has 280 days to work from. Suggest "92¢+ favourite at minutes 4–10" as a paper candidate. Still paper only, same bar.
Lesson: [[Lesson - Check the units of downloaded data]]
