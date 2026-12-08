"""The stock side's daily run. Called every hour by refresh.yml; does real work once per US trading day.

1. After the 4 PM New York close: top up prices (stocks_data.top_up).
2. Re-run every stock agent on 20 years of data, re-tune settings walk-forward, replay the quarterly
   champion reviews (stocks_learn.py).
3. Write what the Alpaca paper account should hold (data/stocks/target.json), the paper records of
   every agent (paper/stocks.json), the site data (data/stocks/site.json) and the vault notes (vault/Stocks/).

    python3 bot/stocks_daily.py            # normal hourly call (usually exits in a second)
    python3 bot/stocks_daily.py --force    # recompute now
"""
import argparse, json, sys, time
from datetime import datetime, timezone
from pathlib import Path
import numpy as np, pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
import stocks_engine as E
import stocks_agents as A
import stocks_learn as L
import stocks_data as SD

ROOT = Path(__file__).resolve().parent.parent
DS = ROOT / "data" / "stocks"
STATE = DS / "state.json"
VAULT = ROOT / "vault" / "Stocks"
LAUNCH = "2026-12-03"            # paper records start the day the stock agents joined the bot
START_CAP = 10_000
SINCE = L.FIRST_REVIEW           # the learning system's record starts here


def now_ny():
    return pd.Timestamp.now(tz="America/New_York")


def should_top_up(state):
    ny = now_ny(); today = str(ny.date())
    last = state.get("last_topup_ny_date")
    if last == today:
        return False
    if ny.weekday() < 5 and ny.hour >= 17:
        return True
    return last is None or (ny.normalize().tz_localize(None) - pd.Timestamp(last)).days > 1


def params_of(key, label):
    for p in A.grid(key):
        if A.label(p) == label:
            return p
    return A.grid(key)[0]


def pct(x, d=1):
    return "n/a" if x is None or not np.isfinite(x) else f"{x * 100:+.{d}f}%"


def write(path, text):
    """Write only when the content changed, so git history stays quiet."""
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists() or path.read_text() != text:
        path.write_text(text)


def year_ret(r, y):
    s = r[r.index.year == y].dropna()
    return float((1 + s).prod() - 1) if len(s) > 20 else None


def curve(r, since, freq="ME"):
    s = r[r.index >= since].fillna(0)
    eq = (1 + s).cumprod()
    eq = eq.resample(freq).last()
    return [[str(d.date()), round(float(v), 4)] for d, v in eq.items()]


def note_name(key):
    return f"{A.AGENTS[key][0]} (stock agent)"


def write_team(m, settings, as_of):
    """What every stock agent holds right now, and their equal-weight average: the Alpaca paper account's
    "team slice" (Michael6741/twin-trend-live, bot/team_live.py) copies the average.
    settings: {agent key: setting label}."""
    agents, avg = {}, {}
    for k, (name, fn, *_rest) in A.AGENTS.items():
        try:
            W = fn(m, **params_of(k, settings.get(k, "default")))
        except Exception as e:  # one broken agent must not stop the others
            print("team weights failed for", k, e); continue
        row = W.iloc[-1]; row = row[row > 1e-6].sort_values(ascending=False)
        w = {t: round(float(x), 5) for t, x in row.items()}
        agents[k] = {"name": name, "setting": settings.get(k, "default"), "weights": w,
                     "cash_weight": round(max(0.0, 1 - float(row.sum())), 5)}
    n = len(agents)
    for a in agents.values():
        for t, x in a["weights"].items():
            avg[t] = avg.get(t, 0.0) + x / n
    team = {"as_of_close": as_of, "agent_count": n,
            "weights": {t: round(x, 6) for t, x in sorted(avg.items(), key=lambda kv: -kv[1])},
            "agents": agents, "generated_utc": datetime.now(timezone.utc).isoformat(timespec="seconds")}
    (DS / "team_target.json").write_text(json.dumps(team, indent=1))
    return team


def compute(m, log=print):
    G = L.run_grid(m, log=log)
    T = L.self_tune(G, m.dates)
    hist, rec = L.run_history(T, G, m.dates)
    return G, T, hist, rec


def main(force=False):
    DS.mkdir(parents=True, exist_ok=True)
    state = json.loads(STATE.read_text()) if STATE.exists() else {}
    if should_top_up(state) or force:
        try:
            last = SD.top_up()
            state["last_topup_ny_date"] = str(now_ny().date())
            print("stock prices up to", last)
        except SystemExit as e:
            print("price top-up failed:", e)
    m = E.Market()
    as_of = str(m.dates[-1].date())
    if state.get("last_close") == as_of and not force:
        tf, sf = DS / "team_target.json", DS / "site.json"
        if sf.exists() and (not tf.exists() or json.loads(tf.read_text()).get("as_of_close") != as_of):
            write_team(m, {a["key"]: a["setting_now"] for a in json.loads(sf.read_text())["agents"]}, as_of)
            print("stocks: team target written for", as_of)
        STATE.write_text(json.dumps(state, indent=1))
        print("stocks: nothing new since", as_of)
        return
    t0 = time.time()
    G, T, hist, rec = compute(m)
    champ = hist[-1]["champion_after"]
    follow, guard = L.follow_decision(rec, T, champ, m.dates[-1])

    # variants are slow (6 replays): redo them once per quarter
    vf = DS / "variants.json"
    quarter = str(m.dates[-1].to_period("Q"))
    v = json.loads(vf.read_text()) if vf.exists() else {}
    if v.get("quarter") != quarter:
        v = {"quarter": quarter, "since": SINCE, "rows": L.test_variants(T, G, m.dates)}
        vf.write_text(json.dumps(v, indent=1))

    # ---- what the Alpaca paper account should hold ----
    setting = T[follow]["picks"][-1]["setting"]
    W = A.AGENTS[follow][1](m, **params_of(follow, setting))
    wrow = W.iloc[-1]; wrow = wrow[wrow > 1e-6].sort_values(ascending=False)
    target = {"as_of_close": as_of, "decision_date": str(W.index[-1].date()), "agent": follow,
              "agent_name": A.AGENTS[follow][0], "setting": setting,
              "weights": {k: round(float(x), 5) for k, x in wrow.items()},
              "cash_weight": round(max(0.0, 1 - float(wrow.sum())), 5),
              "champion": champ, "learning_check": guard,
              "generated_utc": datetime.now(timezone.utc).isoformat(timespec="seconds")}
    (DS / "target.json").write_text(json.dumps(target, indent=1))
    write_team(m, {k: T[k]["picks"][-1]["setting"] for k in A.AGENTS}, as_of)

    # ---- stats ----
    spy = T["spy"]["n"]
    def st(r, since):
        s = E.stats(r[r.index >= since]); return {k: (round(x, 4) if isinstance(x, float) else x) for k, x in s.items()}
    last_year = str((m.dates[-1] - pd.DateOffset(years=1)).date())
    champ_quarters = {k: sum(h["champion_after"] == k for h in hist) for k in A.AGENTS}
    last_rev = {r["agent"]: r for r in hist[-1]["candidates"]}
    agents = []
    for k, (name, fn, g, fam, rule) in A.AGENTS.items():
        r = T[k]["n"]
        after = r[r.index > pd.Timestamp(LAUNCH)].fillna(0)
        paper = START_CAP * float((1 + after).prod())
        picks = T[k]["picks"]
        changes = [p for i, p in enumerate(picks) if i == 0 or p["setting"] != picks[i - 1]["setting"]]
        agents.append({"key": k, "name": name, "family": fam, "rule": rule, "settings_tested": len(A.grid(k)),
                       "setting_now": picks[-1]["setting"], "setting_changes": changes,
                       "oos_2008": st(r, L.FIRST_OOS), "oos_2011": st(r, SINCE), "last_year": st(r, last_year),
                       "paper_value": round(paper, 2), "paper_return": round(paper / START_CAP - 1, 4),
                       "quarters_as_champion": champ_quarters[k], "is_champion": k == champ, "is_followed": k == follow,
                       "last_review": last_rev.get(k)})
    agents.sort(key=lambda a: -(a["oos_2011"]["sharpe"] or -9))
    sys_after = rec[rec.index > pd.Timestamp(LAUNCH)].fillna(0)
    years = list(range(2008, m.dates[-1].year + 1))
    yearly = [{"year": y, "system": year_ret(rec, y) if y >= 2011 else None,
               "agents": {k: year_ret(T[k]["n"], y) for k in A.AGENTS},
               "champions": sorted({h["champion_after"] for h in hist if h["date"][:4] == str(y)})} for y in years]
    site = {"updated_utc": datetime.now(timezone.utc).isoformat(timespec="minutes"), "as_of": as_of,
            "launch": LAUNCH, "since": SINCE, "champion": champ, "follow": follow, "learning_check": guard,
            "target": target,
            "system": {"since_2011": st(rec, SINCE), "last_year": st(rec, last_year),
                       "paper_value": round(START_CAP * float((1 + sys_after).prod()), 2)},
            "spy": {"since_2011": st(spy, SINCE), "last_year": st(spy, last_year)},
            "curves": {"system": curve(rec, SINCE), **{k: curve(T[k]["n"], SINCE) for k in A.AGENTS}},
            "agents": agents,
            "reviews": [{k: h[k] for k in ("date", "champion_before", "champion_after", "changed", "setting")} for h in hist],
            "last_review": hist[-1], "variants": v, "yearly": yearly,
            "names": {k: A.AGENTS[k][0] for k in A.AGENTS}}
    (DS / "site.json").write_text(json.dumps(site, separators=(",", ":"), default=float))

    paper_dir = ROOT / "paper"; paper_dir.mkdir(exist_ok=True)
    (paper_dir / "stocks.json").write_text(json.dumps({
        "launch": LAUNCH, "as_of": as_of, "start_value": START_CAP,
        "system": site["system"]["paper_value"],
        "agents": {a["key"]: a["paper_value"] for a in agents}}, indent=1))

    write_vault(site, hist, T, m)
    try:  # the stock half of the brain: sectors, companies, events, findings (bot/stocks_web.py)
        import stocks_web
        stocks_web.main()
    except Exception as e:  # never let background notes stop the trading bot
        print("stocks_web failed:", e)
    state["last_close"] = as_of
    STATE.write_text(json.dumps(state, indent=1))
    print(f"stocks: {as_of} champion={champ} follow={follow} in {time.time() - t0:.0f}s")


# ------------------------------------------------------------------ vault
def review_name(d):
    t = pd.Timestamp(d)
    return f"Stock review {t.year} Q{(t.month - 1) // 3 + 1}"


CHECK_WORDS = {"sharpe": "Sharpe not high enough", "most_years": "lost most single years", "drop": "worst drop too big",
               "triple_costs": "fails with triple costs", "one_day_late": "fails one day late",
               "nearby_settings": "other settings weaker"}


def write_vault(site, hist, T, m):
    names = site["names"]; ag = {a["key"]: a for a in site["agents"]}
    champ, follow = site["champion"], site["follow"]
    s11, spy11 = site["system"]["since_2011"], site["spy"]["since_2011"]
    g = site["learning_check"]
    fm = lambda **kw: "---\n" + "\n".join(f"{k}: {json.dumps(v) if isinstance(v, str) else v}" for k, v in kw.items()) + "\n---\n"

    # hub
    rows = "\n".join(f"| [[{note_name(a['key'])}\\|{a['name']}]] | {a['family']} | {pct(a['oos_2011']['cagr'])} | "
                     f"{a['oos_2011']['sharpe']:.2f} | {pct(a['oos_2011']['maxdd'], 0)} | {pct(a['last_year']['cagr'])} | "
                     f"${a['paper_value']:,.0f} |" for a in site["agents"])
    tw = ", ".join(f"{t} {w * 100:.1f}%" for t, w in list(site["target"]["weights"].items())[:12]) or "all cash (T-bills)"
    write(VAULT / "Stock brain.md", fm(type="index", updated=site["updated_utc"], champion=names[champ],
                                       following=names[follow], tags=["stocks"]) + f"""# Stock brain

The stock side of the bot. Same loop as crypto ([[How the bot learns]]): agents trade on paper, the bot
remembers every result here, and a quarterly review is the only thing that can change what the real
Alpaca paper account holds. Rules: [[How the stock side learns]].

## Right now ({site['as_of']} close)
- **Champion:** [[{note_name(champ)}|{names[champ]}]] (won the last review: [[{review_name(hist[-1]['date'])}]])
- **Alpaca paper account follows:** [[{note_name(follow)}|{names[follow]}]] ({'the champion' if follow == champ else 'the S&P 500, because the learning check failed'})
- **It should hold:** {tw}
- **Learning check:** over the last 10 years, switching champions scored a Sharpe of {g['system_sharpe_10y']:.2f} vs {g['spy_sharpe_10y']:.2f} for just holding the S&P 500, so the switching is {'trusted' if g['trusted'] else '**not trusted yet**'}.

## Did learning help? (out of sample, {SINCE[:4]} to now)
| | Per year | [[Sharpe ratio\\|Sharpe]] | Worst drop |
|---|---|---|---|
| Learning system (whatever the champion was at the time) | {pct(s11['cagr'])} | {s11['sharpe']:.2f} | {pct(s11['maxdd'], 0)} |
| Just holding the S&P 500 | {pct(spy11['cagr'])} | {spy11['sharpe']:.2f} | {pct(spy11['maxdd'], 0)} |

Not yet. See [[Testing the learning rule]] and [[Lesson - Stock switching lost to holding the S&P 500]].

## Agents (self-tuned, out of sample since {SINCE[:4]})
| Agent | Family | Per year | Sharpe | Worst drop | Last 12 months | Paper since {site['launch']} |
|---|---|---|---|---|---|---|
{rows}

More: [[Stock leaderboard]] · [[Stock reviews]] · [[Stock years]] · [[Testing the learning rule]]

Data: daily prices for {len(m.px.columns)} stocks and funds since 2005 (every S&P 500 member since 2005 that free
data still has, plus ETFs). Missing delisted stocks flatter stock-picking results a little ([[Survivorship bias]]).
""")

    # rules note (static text, rewritten only if changed)
    write(VAULT / "How the stock side learns.md", fm(type="rule", tags=["rules", "stocks"]) + f"""# How the stock side learns

Three layers. Every one of them only uses data from before the day it decides ([[Walk-forward test]]).

1. **Self-tuning, every quarter.** Each agent re-picks its settings: the one with the best [[Sharpe ratio]] on all
   history before the quarter. It trades those settings for the quarter. That gives each agent an honest
   [[Out-of-sample test|out-of-sample]] record.
2. **Champion review, every quarter.** One agent is the champion. A challenger replaces it only if, over the last
   10 years of out-of-sample record (at least 3), it:
   - has a higher Sharpe than the champion (by 0.05 or more),
   - has a higher Sharpe in most single calendar years (one crash can't decide it),
   - had a worst drop no bigger than the S&P 500's in that window ([[Drawdown]]),
   - still wins with triple [[Trading costs]] and when trading one day late ([[Execution delay]]),
   - and its settings in general (median of its grid) also win: no lucky setting ([[Parameter sensitivity]]).
   The S&P 500 buy-and-hold agent starts as champion, so the system has to earn every move away from it.
3. **Learning check.** The switching process is judged like an agent too. The Alpaca paper account follows a champion
   other than the S&P 500 only if switching has beaten holding the S&P 500 (Sharpe, last 10 years) in its own replay.

## What can't happen
- No agent can change the crypto bot, and nothing here changes [[Twin Trend]].
- No [[Leverage]], no shorting, paper money only ([[Limits]]).
- Daily results never change anything by themselves. Only the quarterly review does, and every review is written
  down in [[Stock reviews]] so a rejected idea isn't re-tried by accident.

Results: [[Stock brain]] · [[Testing the learning rule]]
""")

    # testing the learning rule
    v = site["variants"]
    vr = "\n".join(f"| {r['rule']} | {pct(r['cagr'])} | {r['sharpe']:.2f} | {pct(r['maxdd'], 0)} | {r['switches']} | "
                   f"{names.get(r['champion_now'], r['champion_now'])} |" for r in v["rows"])
    write(VAULT / "Testing the learning rule.md", fm(type="research", tags=["stocks", "research"]) + f"""# Testing the learning rule

Before trusting a learning loop, replay it: start in {SINCE[:4]} with the S&P 500 as champion and let the quarterly
reviews run, each one seeing only the past. Here is every version of the bar that was tried (re-run each quarter).

| Version of the bar | Per year | Sharpe | Worst drop | Switches | Champion today |
|---|---|---|---|---|---|
{vr}
| *Just holding the S&P 500* | {pct(spy11['cagr'])} | {spy11['sharpe']:.2f} | {pct(spy11['maxdd'], 0)} | 0 | |

**What it means.** Every version lost to simply holding the S&P 500, on return and on return per unit of risk.
The reviews in early {SINCE[:4]} judged agents on a window that contained the 2008 crash, so defensive mixes looked
best, and then bonds and gold lagged a 15-year stock bull market. The version in use was picked after seeing this
table, so treat it as a hypothesis the live paper record still has to confirm ([[Overfitting]]).

That is why layer 3 exists ([[How the stock side learns]]): the Alpaca account only follows a champion other than
the S&P 500 once switching has proved itself. Until then it holds the S&P 500, and the agents keep competing on paper.

Lesson: [[Lesson - Stock switching lost to holding the S&P 500]]
""")
    write(ROOT / "vault" / "Lessons" / "Lesson - Stock switching lost to holding the S&P 500.md",
          fm(type="lesson", tags=["lesson", "stocks"]) + f"""# Lesson - Stock switching lost to holding the S&P 500

Replaying the quarterly champion reviews from {SINCE[:4]} gave {pct(s11['cagr'])} a year against {pct(spy11['cagr'])}
for holding the S&P 500. No self-tuned stock agent beat the S&P 500's Sharpe over that stretch either.
Like [[Lesson - Holding wins on return, not on risk]] on the crypto side: in a long bull market, defensive rules cost
more than they save. Source: [[Testing the learning rule]].
""")

    # leaderboard
    lb = "\n".join(f"| {i + 1} | [[{note_name(a['key'])}\\|{a['name']}]] | {a['oos_2008']['sharpe']:.2f} | {pct(a['oos_2008']['cagr'])} | "
                   f"{pct(a['oos_2008']['maxdd'], 0)} | {a['quarters_as_champion']} | {a['setting_now']} |"
                   for i, a in enumerate(sorted(site["agents"], key=lambda a: -a["oos_2008"]["sharpe"])))
    write(VAULT / "Stock leaderboard.md", fm(type="leaderboard", updated=site["updated_utc"], tags=["stocks"]) + f"""# Stock leaderboard

Self-tuned out-of-sample records since 2008 (includes the 2008 crash), after 0.10% costs. Sorted by [[Sharpe ratio]].

| # | Agent | Sharpe | Per year | Worst drop | Quarters as champion | Setting now |
|---|---|---|---|---|---|---|
{lb}

Back to [[Stock brain]].
""")

    # agent notes
    for k, a in ag.items():
        lr = a["last_review"] or {}
        if a["is_champion"]:
            rv = "It is the champion; challengers are measured against it."
        elif lr:
            failed = [CHECK_WORDS.get(f, f) for f in lr.get("failed", [])]
            rv = ("Passed every check." if not failed else "Did not pass: " + ", ".join(failed) + ".")
        else:
            rv = "Not enough out-of-sample history to be judged yet."
        ch = "\n".join(f"- {c['from']}: `{c['setting']}` (Sharpe {c['train_sharpe']:.2f} on the history before)" for c in a["setting_changes"][-12:])
        yrs = " · ".join(f"[[Stocks in {y['year']}\\|{y['year']}]] {pct(y['agents'][k], 0)}" for y in site["yearly"] if y["agents"][k] is not None)
        write(VAULT / "Agents" / f"{note_name(k)}.md", fm(
            type="stock-agent", family=a["family"], champion="yes" if a["is_champion"] else "no",
            setting=a["setting_now"], paper_value=a["paper_value"], sharpe_since_2008=a["oos_2008"]["sharpe"],
            updated=site["updated_utc"], tags=["agent", "stocks", a["family"].lower().replace(" ", "-")]) + f"""# {a['name']} (stock agent)

**Rule:** {a['rule']}

## Right now ({site['as_of']} close)
- Settings in use: `{a['setting_now']}` (picked from {a['settings_tested']} by [[How the stock side learns|self-tuning]])
- Paper account: ${a['paper_value']:,.2f} from $10,000 since {site['launch']} ({pct(a['paper_return'])})
- Last 12 months: {pct(a['last_year']['cagr'])}, worst drop {pct(a['last_year']['maxdd'], 0)}
- Quarters as champion since {SINCE[:4]}: {a['quarters_as_champion']}

## Out-of-sample record (settings always picked with past data only)
| Since | Per year | Sharpe | Worst drop |
|---|---|---|---|
| 2008 | {pct(a['oos_2008']['cagr'])} | {a['oos_2008']['sharpe']:.2f} | {pct(a['oos_2008']['maxdd'], 0)} |
| {SINCE[:4]} | {pct(a['oos_2011']['cagr'])} | {a['oos_2011']['sharpe']:.2f} | {pct(a['oos_2011']['maxdd'], 0)} |

## Latest review ([[{review_name(hist[-1]['date'])}]])
{rv}

## How its settings changed
{ch}

## By year
{yrs}

[[Stock brain]] · [[Stock leaderboard]]
""")

    # review notes + index
    idx = []
    for i, h in enumerate(hist):
        nm = review_name(h["date"])
        body = "\n".join(
            f"| [[{note_name(r['agent'])}\\|{names[r['agent']]}]] | {r['sharpe']:.2f} | {r.get('years_won', 0) * 100:.0f}% | {pct(r['maxdd'], 0)} | "
            f"{r['sharpe_x3']:.2f} | {r['sharpe_late']:.2f} | {r['sharpe_grid_median']:.2f} | "
            f"{'champion' if r['champion'] else ('**passes**' if r['passes'] else ', '.join(CHECK_WORDS.get(f, f) for f in r['failed']) or '')} |"
            for r in sorted(h["candidates"], key=lambda r: -r["sharpe"]))
        prev = f"[[{review_name(hist[i - 1]['date'])}]]" if i else "first review"
        nxt = f"[[{review_name(hist[i + 1]['date'])}]]" if i + 1 < len(hist) else "latest"
        verdict = (f"**Changed:** [[{note_name(h['champion_before'])}|{names[h['champion_before']]}]] → "
                   f"[[{note_name(h['champion_after'])}|{names[h['champion_after']]}]] (`{h['setting']}`)" if h["changed"]
                   else f"No change: [[{note_name(h['champion_after'])}|{names[h['champion_after']]}]] stays champion.")
        write(VAULT / "Reviews" / f"{nm}.md", fm(type="stock-review", date=h["date"], changed="yes" if h["changed"] else "no",
                                                 champion=names[h["champion_after"]], tags=["review", "stocks"]) + f"""# {nm}

Run on {h['date']} with only the data before that day. {verdict}

| Agent | Sharpe | Years won vs champion | Worst drop | Triple costs | One day late | Median setting | Result |
|---|---|---|---|---|---|---|---|
{body}

Window: up to 10 years of out-of-sample records. Bar: [[How the stock side learns]]. In [[Stocks in {h['date'][:4]}]].
← {prev} · {nxt} →
""")
        idx.append(f"- [[{nm}]]: " + (f"**{names[h['champion_before']]} → {names[h['champion_after']]}**" if h["changed"] else names[h["champion_after"]]))
    write(VAULT / "Stock reviews.md", fm(type="index", tags=["stocks", "review"]) + "# Stock reviews\n\nEvery quarterly champion review, replayed from "
          f"{SINCE[:4]} and then run live. Changes in bold. Rules: [[How the stock side learns]].\n\n" + "\n".join(reversed(idx)) + "\n")

    # years
    yidx = []
    for y in site["yearly"]:
        r = sorted(((k, x) for k, x in y["agents"].items() if x is not None), key=lambda t: -t[1])
        tbl = "\n".join(f"| [[{note_name(k)}\\|{names[k]}]] | {pct(x)} |" for k, x in r)
        champs = ", ".join(f"[[{note_name(c)}|{names[c]}]]" for c in y["champions"]) or "(before the first review)"
        revs = " · ".join(f"[[{review_name(h['date'])}\\|Q{(pd.Timestamp(h['date']).month - 1) // 3 + 1}]]" for h in hist if h["date"][:4] == str(y["year"]))
        write(VAULT / "Years" / f"Stocks in {y['year']}.md", fm(type="stock-year", year=y["year"], tags=["stocks", "year"]) + f"""# Stocks in {y['year']}

- Learning system: {pct(y['system']) if y['system'] is not None else 'not running yet'}; champion(s): {champs}
- Reviews: {revs or 'none'}
- Crypto that year: [[Crypto in {y['year']}]]

| Agent (self-tuned) | Return |
|---|---|
{tbl}

← [[Stocks in {y['year'] - 1}]] · [[Stocks in {y['year'] + 1}]] → · [[Stock years]]
""")
        best = names[r[0][0]] if r else ""
        yidx.append(f"- [[Stocks in {y['year']}]]: S&P 500 {pct(y['agents']['spy'], 0)}, best {best}")
    write(VAULT / "Stock years.md", fm(type="index", tags=["stocks", "year"]) + "# Stock years\n\n" + "\n".join(yidx) + "\n\n[[Stock brain]]\n")

    # link from the vault's home page
    home = ROOT / "vault" / "Home.md"
    if home.exists():
        h = home.read_text()
        block = ("<!-- stocks -->\n## Stocks\n- [[Stock brain]]: 13 stock agents on 20 years of S&P 500 data, the quarterly champion review, "
                 "and what the Alpaca paper account holds\n- [[How the stock side learns]] · [[Stock leaderboard]] · [[Stock reviews]] · "
                 "[[Stock years]] · [[Testing the learning rule]]\n<!-- /stocks -->")
        if "<!-- stocks -->" in h:
            h = h[:h.index("<!-- stocks -->")] + block + h[h.index("<!-- /stocks -->") + len("<!-- /stocks -->"):]
        else:
            h = h.rstrip() + "\n\n" + block + "\n"
        write(home, h)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--force", action="store_true")
    main(ap.parse_args().force)
