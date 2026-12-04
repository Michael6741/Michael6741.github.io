"""Research feed: gathers outside information into the vault, on GitHub's servers (see .github/workflows/crawl.yml),
so it keeps going while the owner's computer is off.

Sources (all public, read through their official feeds or APIs; headlines and links only, no article text):
  - crypto news headlines: CoinDesk, Cointelegraph, Decrypt, Bitcoin Magazine (RSS)
  - new research papers on crypto trading and markets: arXiv (q-fin categories)
  - the whole crypto market each day: CoinGecko (total market cap, volume, BTC and ETH dominance)

Writes:
  data/feed/headlines.csv, papers.csv, global.csv, status.json   machine-readable, for agents and research
  vault/Feed/News YYYY-MM-DD.md                                   one note per day, linked to coins and topics
  vault/Feed/Research papers.md, vault/Feed/Feed.md               newest papers, and the hub (trends, sources)

Run:  python3 bot/crawl.py
"""
import csv
import json
import re
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path

import requests

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vault_knowledge as K  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "feed"
VAULT = ROOT / "vault" / "Feed"
UA = {"User-Agent": "Mozilla/5.0 (compatible; research-feed/1.0)"}
NOW = datetime.now(timezone.utc)

NEWS = {
    "CoinDesk": "https://www.coindesk.com/arc/outboundfeeds/rss/",
    "Cointelegraph": "https://cointelegraph.com/rss",
    "Decrypt": "https://decrypt.co/feed",
    "Bitcoin Magazine": "https://bitcoinmagazine.com/.rss/full/",
}
ARXIV = ("http://export.arxiv.org/api/query?search_query=(abs:bitcoin+OR+abs:cryptocurrency+OR+abs:crypto)+AND+"
         "(cat:q-fin.TR+OR+cat:q-fin.ST+OR+cat:q-fin.PM+OR+cat:q-fin.CP+OR+cat:q-fin.GN)"
         "&sortBy=submittedDate&sortOrder=descending&max_results=60")
GECKO = "https://api.coingecko.com/api/v3/global"

# words in a headline -> the vault note it links to
TOPICS = {
    "Regulatory risk": r"\b(SEC|CFTC|regulat\w*|lawsuit|ban(s|ned)?|bill|legislat\w*|court|sanction\w*)\b",
    "Exchange risk": r"\b(hack(s|ed|er|ers)?|stolen|breach|insolven\w*|bankrupt\w*|withdrawals? (halted|paused))\b",
    "Smart contract risk": r"\b(exploit(s|ed)?|drain(s|ed)?|bug|vulnerab\w*)\b",
    "Stablecoins": r"\b(stablecoins?|USDT|USDC|Tether|depeg\w*)\b",
    "ETFs": r"\bETFs?\b",
    "Liquidation": r"\bliquidat\w*\b",
    "Funding rates": r"\bfunding rates?\b",
    "Leverage": r"\b(leverage\w*|margin)\b",
    "Bitcoin halving": r"\bhalving\b",
    "DeFi": r"\bDeFi\b",
    "Market sentiment": r"\b(fear|greed|sentiment|panic|euphori\w*)\b",
    "On-chain data": r"\b(on-chain|whales?|miners?|hash ?rate)\b",
    "Bear market": r"\b(bear market|sell-?off|plunge\w*|crash\w*|slump\w*)\b",
    "Bull market": r"\b(bull market|rall(y|ies|ied)|surge\w*|record high|all-time high)\b",
}
TOPIC_LINK = {"ETFs": "Spot Bitcoin ETFs approved (2024)|ETFs"}


def coin_patterns():
    pats = {}
    for tk, v in K.COINS.items():
        name = v[0]
        # tickers must be upper-case words (so "DOT" matches but "dot" doesn't); names any case
        pats[tk] = (re.compile(rf"\b{re.escape(tk)}\b"), re.compile(rf"\b{re.escape(name)}\b", re.I) if len(name) > 3 else None)
    return pats


COINS = coin_patterns()


def tag(text):
    coins = [tk for tk, (a, b) in COINS.items() if a.search(text) or (b and b.search(text))]
    topics = [t for t, p in TOPICS.items() if re.search(p, text, re.I if t not in ("ETFs",) else 0)]
    return coins, topics


# ---------- storage ----------
def read_csv(name):
    p = DATA / name
    if not p.exists():
        return []
    with p.open(newline="") as f:
        return list(csv.DictReader(f))


def write_csv(name, rows, fields):
    DATA.mkdir(parents=True, exist_ok=True)
    with (DATA / name).open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)


def get(url, timeout=30):
    r = requests.get(url, headers=UA, timeout=timeout)
    r.raise_for_status()
    return r


# ---------- sources ----------
def fetch_news():
    found, status = [], {}
    for src, url in NEWS.items():
        try:
            root = ET.fromstring(get(url).content)
            n = 0
            for it in root.iter("item"):
                title = (it.findtext("title") or "").strip()
                link = (it.findtext("link") or "").strip()
                if not title or not link:
                    continue
                try:
                    when = parsedate_to_datetime(it.findtext("pubDate")).astimezone(timezone.utc)
                except Exception:
                    when = NOW
                coins, topics = tag(title)
                found.append({"time": when.strftime("%Y-%m-%d %H:%M"), "source": src, "title": re.sub(r"\s+", " ", title),
                              "link": link.split("?")[0], "coins": " ".join(coins), "topics": "; ".join(topics)})
                n += 1
            status[src] = {"ok": True, "items": n}
        except Exception as e:  # one broken feed shouldn't stop the others
            status[src] = {"ok": False, "error": str(e)[:200]}
    return found, status


def fetch_papers():
    ns = {"a": "http://www.w3.org/2005/Atom"}
    try:
        root = ET.fromstring(get(ARXIV, 60).content)
        out = []
        for e in root.findall("a:entry", ns):
            pid = e.findtext("a:id", "", ns).rsplit("/", 1)[-1]
            summary = re.sub(r"\s+", " ", e.findtext("a:summary", "", ns)).strip()
            out.append({"id": pid, "date": e.findtext("a:published", "", ns)[:10],
                        "title": re.sub(r"\s+", " ", e.findtext("a:title", "", ns)).strip(),
                        "authors": ", ".join(a.findtext("a:name", "", ns) for a in e.findall("a:author", ns)[:4]),
                        "link": f"https://arxiv.org/abs/{pid}",
                        "summary": summary[:400] + ("..." if len(summary) > 400 else "")})
        return out, {"ok": True, "items": len(out)}
    except Exception as e:
        return [], {"ok": False, "error": str(e)[:200]}


def fetch_global():
    try:
        d = get(GECKO).json()["data"]
        return {"date": NOW.strftime("%Y-%m-%d"), "total_mcap_usd": round(d["total_market_cap"]["usd"]),
                "total_volume_usd": round(d["total_volume"]["usd"]),
                "btc_dominance": round(d["market_cap_percentage"]["btc"], 2),
                "eth_dominance": round(d["market_cap_percentage"]["eth"], 2),
                "mcap_change_24h": round(d.get("market_cap_change_percentage_24h_usd", 0), 2)}, {"ok": True}
    except Exception as e:
        return None, {"ok": False, "error": str(e)[:200]}


# ---------- vault ----------
def links(names, fmt=lambda n: n):
    return " · ".join(f"[[{fmt(n)}]]" for n in names)


def topic_link(t):
    return TOPIC_LINK.get(t, t)


def day_note(day, rows):
    rows = sorted(rows, key=lambda r: r["time"], reverse=True)
    coins = Counter(c for r in rows for c in r["coins"].split())
    topics = Counter(t for r in rows for t in r["topics"].split("; ") if t)
    lines = [f"- {r['time'][11:]} · {r['source']}: [{r['title'].replace('[', '(').replace(']', ')')}]({r['link']})"
             + (f" · {links(r['coins'].split())}" if r["coins"] else "") for r in rows]
    text = f"""---
type: news
date: {day}
headlines: {len(rows)}
tags: [news]
---
# News {day}

{len(rows)} crypto headlines gathered automatically (times UTC). Headlines and links only: open a link to read the story.

**Coins in the news:** {", ".join(f"[[{c}]] ({n})" for c, n in coins.most_common(10)) or "none"}
**Topics:** {", ".join(f"[[{topic_link(t)}]] ({n})" for t, n in topics.most_common()) or "none"}

{chr(10).join(lines)}

All days: [[Feed]] · Today's market: [[Market now]]
"""
    (VAULT / f"News {day}.md").write_text(text)


def papers_note(papers):
    papers = sorted(papers, key=lambda p: p["date"], reverse=True)[:60]
    body = "\n\n".join(f"### [{p['title']}]({p['link']})\n{p['date']} · {p['authors']}\n> {p['summary']}" for p in papers)
    (VAULT / "Research papers.md").write_text(f"""---
type: feed
tags: [feed, research]
---
# Research papers

The newest papers on crypto trading and markets from [arXiv](https://arxiv.org) (quantitative finance), gathered automatically. Worth a look when an idea could be tested: add it to the [[Ideas inbox]].

Careful: a paper's backtest isn't proof. Most published trading results fade out of sample ([[Overfitting]], [[Lesson - Great backtests can be fake]]).

{body}

Back to [[Feed]]
""")


def hub(headlines, glob, status):
    days = sorted({r["time"][:10] for r in headlines}, reverse=True)
    wk = (NOW - timedelta(days=7)).strftime("%Y-%m-%d")
    prev = (NOW - timedelta(days=14)).strftime("%Y-%m-%d")
    last = Counter(c for r in headlines if r["time"][:10] >= wk for c in r["coins"].split())
    before = Counter(c for r in headlines if prev <= r["time"][:10] < wk for c in r["coins"].split())
    tl = Counter(t for r in headlines if r["time"][:10] >= wk for t in r["topics"].split("; ") if t)
    tb = Counter(t for r in headlines if prev <= r["time"][:10] < wk for t in r["topics"].split("; ") if t)
    rows = "\n".join(f"| [[{c}]] | {n} | {before.get(c, 0)} |" for c, n in last.most_common(12))
    trows = "\n".join(f"| [[{topic_link(t)}]] | {n} | {tb.get(t, 0)} |" for t, n in tl.most_common())
    g = glob[-1] if glob else None
    gtxt = (f"- Total crypto market cap: ${float(g['total_mcap_usd']) / 1e12:.2f} trillion ({float(g['mcap_change_24h']):+.1f}% in 24 hours)\n"
            f"- 24-hour trading volume: ${float(g['total_volume_usd']) / 1e9:.0f} billion\n"
            f"- [[BTC]] dominance: {float(g['btc_dominance']):.1f}% · [[ETH]] dominance: {float(g['eth_dominance']):.1f}%\n"
            f"- Daily history: `data/feed/global.csv` ({len(glob)} day{'s' if len(glob) != 1 else ''})") if g else "Not available yet."
    st = "\n".join(f"- {k}: " + (f"ok ({v.get('items', '')} items)" if v.get("ok") else f"failed ({v.get('error', '')[:80]})") for k, v in status.items())
    (VAULT / "Feed.md").write_text(f"""---
type: feed
updated: {NOW.strftime("%Y-%m-%d %H:%M")} UTC
tags: [feed]
---
# Feed

Outside information gathered automatically every 6 hours on GitHub's servers, even when no computer is on. It's **context, not signals**: nothing here changes [[Twin Trend]]'s trades ([[How the bot learns]]). A pattern worth testing goes in the [[Ideas inbox]].

## The whole market (CoinGecko)
{gtxt}

## Coins in the news (headline count)
| Coin | Last 7 days | 7 days before |
|---|---|---|
{rows or "| none yet | | |"}

## Topics in the news
| Topic | Last 7 days | 7 days before |
|---|---|---|
{trows or "| none yet | | |"}

## Daily news notes
{chr(10).join(f"- [[News {d}]]" for d in days[:14]) or "None yet."}

Older days stay in this folder. Machine-readable copies: `data/feed/headlines.csv` and `data/feed/papers.csv`.

## Research
- [[Research papers]]: the newest crypto-trading papers from arXiv

## Sources (last run {NOW.strftime("%Y-%m-%d %H:%M")} UTC)
{st}

Back to [[Home]]
""")


def main():
    VAULT.mkdir(parents=True, exist_ok=True)
    status = {}
    old = read_csv("headlines.csv")
    seen = {r["link"] for r in old}
    news, s = fetch_news()
    status.update(s)
    new = [r for r in news if r["link"] not in seen and not seen.add(r["link"])]
    headlines = sorted(old + new, key=lambda r: r["time"])
    write_csv("headlines.csv", headlines, ["time", "source", "title", "link", "coins", "topics"])

    papers = read_csv("papers.csv")
    pids = {p["id"] for p in papers}
    got, status["arXiv"] = fetch_papers()
    papers += [p for p in got if p["id"] not in pids]
    write_csv("papers.csv", papers, ["id", "date", "title", "authors", "link", "summary"])

    glob = read_csv("global.csv")
    g, status["CoinGecko"] = fetch_global()
    if g:
        glob = [r for r in glob if r["date"] != g["date"]] + [g]
        write_csv("global.csv", glob, list(g))

    for day in {r["time"][:10] for r in new}:          # rewrite only the days that got new headlines
        day_note(day, [r for r in headlines if r["time"][:10] == day])
    papers_note(papers)
    hub(headlines, glob, status)
    (DATA / "status.json").write_text(json.dumps({"updated": NOW.isoformat(timespec="seconds"), **status}, indent=1))
    print(f"news +{len(new)} (total {len(headlines)}), papers +{len(got) - len([p for p in got if p['id'] in pids])}, "
          f"global {'ok' if g else 'failed'} | " + ", ".join(f"{k}: {'ok' if v.get('ok') else 'FAILED'}" for k, v in status.items()))


if __name__ == "__main__":
    main()
