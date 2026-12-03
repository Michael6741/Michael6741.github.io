---
type: concept
tags: [concept, data]
---
# Funding rates

Perpetual futures never expire, so exchanges keep their price near spot with a small payment every 8 hours between longs and shorts. When funding is high, longs are paying a lot to stay in: the trade is crowded, and crowded longs sometimes unwind fast. When it is negative, shorts are paying.

The [[Funding-rate guard agent]] uses it as a warning light: it follows the trend but steps aside when the week's funding is in the top 10% of the past year. Data: Deribit (since 2018), filled with Kraken Futures. Results: [[Team agents]].

Related: [[Market sentiment]] · [[Fear and Greed index]] · [[Leverage]]
