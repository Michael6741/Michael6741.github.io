# Instructions for every Claude session on this repo

Read by Claude Code on the Mac, the Windows PC, the Claude app and cloud sessions alike. Several sessions
and two bots work on this repo at once, so these rules keep them from breaking each other's work.
`README.md` explains how the site and bot work; this file is how to work on them.

## The owner
Mikey is learning as he goes: explain results in plain language, give a recommendation rather than a
survey of options, and ask before anything hard to undo. Paper money only: there are no exchange keys here.

## Before and after any work
- **Pull first** (`git pull --rebase --autostash`). Bots commit to `main` all day: the hourly paper bot
  ("Hourly paper bot update", which also runs the research crawler) and manual "Research feed update" runs.
- **Push when done**, so other sessions see the work. Pull again right before pushing.
- **When merging, check workflow files line by line.** A merge on 2026-12-03 dropped the `outputs:` block
  from the `pick` job in `.github/workflows/refresh.yml` and every hourly run failed until it was restored.
  After changing a workflow, run it once (`gh workflow run refresh.yml`) and check it succeeds.
- Don't commit `vault/.obsidian/` files other than `graph.json`, or `.DS_Store`.

## Where things run
- The hourly bot (`refresh.yml`) runs on the Windows PC when it's on (self-hosted runner "home-pc"),
  otherwise on GitHub. Workflow steps call `python`, not `python3`, so the PC finds its Python.
  `PYTHONUTF8=1` is set; still pass `encoding="utf-8"` when new code reads or writes notes.
- The research crawler (`bot/crawl.py`) runs as a step of the hourly bot; each source has its own interval and robots.txt
  is obeyed. `crawl.yml` runs it by hand (all sources). It and `fetch-extra.yml` use the same pick: PC first, GitHub if the PC is off.
  Only the tiny "pick" job always runs on GitHub (it has to check whether the PC is online).
- `kalshi-live.yml` always runs on GitHub (never the PC): `bot/kalshi15_live.py` publishes Kalshi's 15-minute BTC/ETH
  numbers every minute by force-pushing one commit to the `kalshi-live` branch, which the home page reads. Don't put anything else on that branch.
- The desktop app (`desktop/`, installed by `setup/desktop-app.ps1`) only displays the repo and dispatches workflows;
  never give it its own bot loop. It hard-resets its own copy in `%LOCALAPPDATA%\TwinTrendDesktop`, so don't edit there.
- On the Mac, the GitHub CLI is at `~/.local/bin/gh` and system Python has no pandas: use a virtualenv.

## Kalshi
`bot/forecast_live.py` only READS Kalshi's public prices (no account, no key) into `data/kalshi/`; `bot/kalshi_bets.py`
logs PAPER bets at those prices (`data/kalshi/bets.csv`, `bets.json`, shown on predict.html) and never places orders.
`bot/kalshi_sim.py` replays past markets (`data/kalshi/history/`, downloaded on the PC by `kalshi_history.py`) weekly
and rewrites `data/kalshi/sim*.json` and `vault/Research/Kalshi betting simulation.md`. Kalshi trading,
even on the demo exchange, needs the bar in `vault/Ideas/Kalshi demo bot.md` and the owner's yes.

## Changing the real bot
`bot/strategy.py` (Twin Trend) changes **only** if an idea clears the bar in `vault/Rules/How the bot learns.md`
**and** the owner says yes. Candidates run first as paper agents next to Twin Trend: the
"Twin Trend + halving filter" agent (family "Candidate", `bot/team.py`) has been on test since 2026-12-03.

## The vault (`vault/`)
- It's the shared memory: put findings there, not only in chat. Research loop: idea in `Ideas/` →
  backtest with the six tests → `Research/` note + `Reviews/` decision → `Lessons/` → link from `Home.md`.
  Keep the code in `bot/` and the numbers in `results/` so every result can be re-run.
- **Many notes are rewritten by code, so hand edits to them are lost:** `Agents/`, `Market/`, `Memory/`,
  `Journal/`, `Trades/`, `Feed/`, `Coins/`, `Years/`, `Months/`, `Cycles/`, `Findings/`, `Events/`, `Who/`,
  `Indicators/`, `Risks/`, `Predictions/`, everything in `Stocks/` and many `Concepts/`. Change their generator
  in `bot/` instead (`agents.py`, `market.py`, `memory.py`, `crawl.py`, `vault_web.py`, `vault_knowledge.py`,
  `stocks_daily.py`, `stocks_web.py`, `stocks_knowledge.py`, `predict.py`, `forecast_live.py`, `kalshi_bets.py`, `kalshi15.py`, `kalshi15_sim.py`, `kalshi15_learn.py`). Text between `<!-- stockweb -->` markers is
  rewritten by `stocks_web.py`, which deletes notes it no longer writes in its own `Stocks/` folders.
- Safe to edit by hand: `Research/`, `Reviews/`, `Ideas/`, `Strategies/`, `Rules/`, `Forecasting/`, `Home.md`, and lessons
  you add yourself.
- `bot/autolink.py` runs hourly and links the first plain mention of Bitcoin in each note to `[[Bitcoin]]`
  (`Coins/Bitcoin.md`; `[[BTC]]` is the market-data note `Market/BTC.md`).
- Agent notes list every research, review, idea or lesson note that links to the agent, so linking a
  new finding to `[[<agent name> agent]]` or its strategy note is enough for the agent to "recall" it.
- Any backtest that looks too good is a bug until proven otherwise (check for look-ahead first).
