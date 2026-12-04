---
type: research
date: 2026-12-03
report: "https://claude.ai/artifact/7qW9T8xFEojKSovc1tmkCt"
site_report: "https://michael6741.github.io/report.html"
tags: [research]
---
# Original backtest (Dec 2026)

The research that produced [[Twin Trend]]. Report: https://claude.ai/artifact/7qW9T8xFEojKSovc1tmkCt (also on the site at report.html).

- Data: daily USD prices for 99 coins (dead ones included) from Yahoo Finance. [[Bitcoin|BTC]] from 2014, most alts from late 2017.
- Research window 2018-03 to 2021-12; test window 2022-01 to now, untouched while designing.
- Costs: 0.10% fee plus 0.05% slippage on BTC/ETH (0.15% on alts), each side.
- Winner: [[Twin Trend]], about 21%/yr with a 28% worst drop in the test window.
- Rejected: [[Alt-coin momentum rotation]], [[Breadth filter]].
- Concepts: [[Backtesting]] · [[Out-of-sample test]] · [[Survivorship bias]] · [[Trading costs]] · [[Overfitting]] · [[200-day moving average]]
- Raw numbers live in the repo's `results/` folder.
