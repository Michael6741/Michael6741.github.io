# Twin Trend crypto bot

Live dashboard: https://michael6741.github.io

A research and paper-trading bot for Bitcoin and Ether. **Simulated money only**: there are no exchange keys
in this repo and it cannot place real orders.

## How the site updates
`.github/workflows/refresh.yml` runs every hour. It runs `bot/paper.py`, which pulls public prices
(Coinbase, falling back to Yahoo Finance), makes at most one trading decision per daily close, and writes:
- `paper/` the paper account (`state.json`, `equity.csv`, `trades.csv`)
- `data/snapshot.json` the data `index.html` renders

You can also run it by hand from the Actions tab ("Refresh paper bot" → Run workflow).

## The bot's memory (Obsidian vault)
`vault/` is an Obsidian vault the bot writes to on every run (`bot/memory.py`):
- `Journal/` one note per daily close: what it saw, what it decided, why
- `Trades/` one note per paper trade, with the signal and, once the position is closed, the outcome
- `Memory/Trade memory.md` rebuilt every hour from every past trade: rides won/lost, whipsaws, fees,
  drawdown vs the backtest, and flags for review
- `Market/` 16 years of BTC/ETH history turned into notes (bull and bear markets, crashes, volatility,
  signal stats, halvings) plus `Market now`: today vs history and what followed similar past days
  (`bot/market.py`, data in `data/history/`). Context only; it never changes a trade
- `Agents/` one memory note per agent plus `Agent leaderboard` (see below)
- `Concepts/`, `Events/`, `Lessons/` small cross-linked notes so Obsidian's graph view shows how it all connects
- `Strategies/`, `Research/`, `Reviews/`, `Ideas/`, `Rules/` the research so far and the rules for changing the bot

Memory can pause the bot (`vault/Rules/Controls.md`, `paused: true`) and raise flags. It never changes
the strategy; changes go through a tested review (`vault/Rules/How the bot learns.md`).
Open it on a Mac: see `vault/Setup on your Mac.md`.

## Trade database and smarter agents
`python3 bot/tradedb.py` (needs pyarrow, about a minute on 4 cores) replays all 20 agents with every
setting in `agents.GRIDS` and four add-ons on 31 coins (`data/history/`) and saves every simulated trade
to `data/tradedb/*.parquet` (about 1.24 million rows). It then tests a self-tuning version of each agent
(re-picks settings + add-on every January from earlier data only) against the original from 2019 on,
with triple costs and one-day-late stress tests, and keeps the upgrade only if it wins
(`results/agent_upgrades.json`). Upgraded agents re-tune themselves on the runner each January.

## The 20 agents
`bot/agents.py` runs every method from the strategy shootout as its own $10,000 paper account, using the
settings the shootout picked on 2011-2018 data. Each hourly run updates their signals and accounts
(`paper/agents.json`, `paper/agent_trades.csv`) and writes `data/agents.json`, which `agents.html`
shows. On-chain agents need Coin Metrics' community API and sit in cash when it isn't reachable or is stale.
Agents never affect the bot's own trades.

## Files
- `bot/download.py`   daily USD prices for 99 coins (incl. dead ones) from Yahoo Finance -> data/prices.parquet
- `bot/engine.py`     backtest engine (fees 0.10% + slippage 0.05% BTC/ETH, 0.15% alts, per side)
- `bot/strategies.py` all candidate strategies tested
- `bot/research.py`   grid search, research window 2018-03..2021-12, test 2022-01..now (results/grid.csv)
- `bot/evaluate.py`   final evaluation, robustness, stress tests, walk-forward (results/)
- `bot/strategy.py`   THE strategy the bot trades (Twin Trend: 50d trend, 40% vol target, ETH/BTC tilt, 10% band)
- `bot/paper.py`      the paper-trading bot
- `bot/agents.py`     the 20 shootout methods as paper-trading agents
- `bot/market.py`     market history notes and today's similar-past-markets note
- `bot/memory.py`     writes the bot's journal, trade notes and trade memory into vault/
- `bot/simlab.py`     simulation lab: ~4,400 rules run through 1,600 simulated market histories (reshuffled real
                      history + made-up economies), survivors checked on unseen real years -> results/simlab*.json
                      (`python bot/simlab.py`, ~20 min; findings in vault/Research/Simulation lab (Dec 2026).md)

## Run
    pip install pandas numpy requests pyarrow
    python3 bot/download.py && python3 bot/research.py && python3 bot/evaluate.py
    python3 bot/paper.py --dry            # today's decision, nothing saved
    python3 bot/paper.py                  # record it in paper/ (state.json, trades.csv, equity.csv)
Cron (just after the 00:00 UTC daily close):  5 0 * * *  cd /path/cryptobot && python3 bot/paper.py

paper.py uses Coinbase public prices when reachable, else Yahoo Finance.
Going live later: add an exchange client (e.g. ccxt) behind paper.py's fill step, with an API key that
can trade but has withdrawals disabled. Not built on purpose.

## Stocks (Dec 2026)
`stocks.html` + `vault/Stocks/`. 13 stock agents (`bot/stocks_agents.py`) run on daily prices for every
S&P 500 member since 2005 that free data has, plus ETFs (`data/stocks/`). `bot/stocks_learn.py` re-tunes
each agent every quarter with past data only and runs a quarterly champion review with the same bar as the
crypto bot; `bot/stocks_daily.py` does this once per US trading day from `refresh.yml` and publishes
`data/stocks/target.json`, which the private twin-trend-live repo trades on Alpaca paper.

After each new close it also runs `bot/stocks_web.py` (facts in `bot/stocks_knowledge.py`), which rebuilds
the stock half of the vault from the price data: `Stocks/Sectors`, `Companies` (50 big US companies),
`Events` (US market events since 2006), `Cycles` (S&P 500 bull and bear markets), `Macro` (the Fed, rates,
recessions, bonds, gold), `Who`, `Findings` (measured stock findings), plus strategy concepts in `Concepts/`
and cross-agent trade patterns from the crypto trade database in `Findings/`. Hub: `vault/Stocks/Stock market web.md`.

## Prediction market (Dec 2026)
`predict.html` + `bot/predict.py` (hourly step of `refresh.yml`) + `vault/Predictions/Prediction market.md`.
Play money only. The bot keeps yes/no questions open (Bitcoin and Ether price, an 8% Bitcoin drop, SPY, QQQ,
the VIX, the 10-year yield, unemployment, inflation). Every crypto and stock agent turns what it holds into a
forecast and bets P$ against an LMSR market maker; a no-opinion "Market baseline" trader is the yardstick.
Questions settle from the same data the bots use (Coinbase closes, stock closes, FRED) and agents are ranked on
money and Brier score. State lives in `data/predict/market.json`; your own bets on the page stay in your browser.
It never changes the real bots.

## Desktop app (Windows)
`desktop/` is "Twin Trend Desktop": the dashboard, agents, stocks, backtest report, a vault reader and a
Bot control page (recent runs of both bots, the PC's runner services, "Run it now" buttons) in its own window.
Install on Windows with one line in PowerShell (no administrator needed), which also adds a Desktop icon:

    irm https://raw.githubusercontent.com/Michael6741/Michael6741.github.io/main/setup/desktop-app.ps1 | iex

It's standard-library Python (`desktop/app.py`) serving a read-only copy of this repo kept in
`%LOCALAPPDATA%\TwinTrendDesktop\site` (refreshed from GitHub every 5 minutes) on 127.0.0.1:8765, shown in an
Edge app window. **Edit app** (button, or the "Edit Twin Trend" icon) opens Claude Code in the Documents clone
(`desktop/edit-app.ps1`); once the change is pushed to `main` the app pulls it and restarts itself if `app.py` changed.
It never runs the bots: "Run it now" asks GitHub to start the normal workflow, so it can't double trade.
