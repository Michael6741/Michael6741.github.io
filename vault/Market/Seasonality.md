---
type: "market"
tags: [market]
---
# Seasonality (BTC)

| Month | Years | Median month | Up months |
|---|---|---|---|
| Jan | 16 | +5% | 56% |
| Feb | 16 | +12% | 69% |
| Mar | 16 | -1% | 50% |
| Apr | 16 | +10% | 69% |
| May | 16 | +7% | 56% |
| Jun | 16 | +2% | 56% |
| Jul | 16 | +8% | 69% |
| Aug | 17 | -8% | 35% |
| Sep | 17 | -2% | 47% |
| Oct | 17 | +11% | 65% |
| Nov | 17 | +8% | 59% |
| Dec | 17 | -3% | 47% |

Average daily move by weekday: Mon +0.49%, Tue +0.42%, Wed +0.49%, Thu +0.16%, Fri +0.32%, Sat +0.29%, Sun +0.12%.

## Lessons
- With about 15 samples per month, none of these differences survive a luck test. Day-of-week and turn-of-month methods failed in the [[Strategy shootout (Dec 2026)]]. Kept here so nobody builds a strategy on them by accident.

Concepts: [[Lesson - Calendar effects are noise]] · [[Overfitting]] · [[Day-of-week]] · [[Turn of the month]]

---
Built by `bot/market.py` from daily closes in `data/history/`. Context for reviews, not a trading rule. See [[How the bot learns]].
