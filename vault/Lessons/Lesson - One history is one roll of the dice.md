---
type: lesson
tags: [lesson, overfitting, simulation]
---
# Lesson - One history is one roll of the dice

The past we can backtest on is a single path out of many that could have happened. In the [[Simulation lab (Dec 2026)]], 2,000 randomly built stock rules were ranked two ways: by their record in real 1949-1989 data, and by how they did across 800 simulated histories. Then both rankings were checked against real 1990-2026.

- The 10 best rules on real history had a [[Sharpe ratio]] of 1.22 when picked and **0.18** afterwards (4%/yr, far worse than just holding the market).
- The 10 best across simulations had 0.80 when picked and **0.59** afterwards (close to what they promised).
- The real-history ranking predicted the future ranking with a correlation of **0.04** (basically none); the simulation ranking with **0.60**. Crypto: 0.08 vs 0.60.

So a rule that looks brilliant on one history is usually lucky. Before trusting a rule, run it through many possible histories and keep it only if it works in most of them. This is the strongest evidence yet for [[Lesson - Great backtests can be fake]] and [[Overfitting]].

Evidence: `results/simlab.json` (key `overfitting`) · All lessons: [[Lessons learned]]
