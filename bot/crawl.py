"""Research crawler: gathers outside information into the vault every hour, as the last step of the hourly bot
(.github/workflows/refresh.yml), so it runs on the Windows PC when it's on and on GitHub's servers when it's off.
It can also be run on its own with .github/workflows/crawl.yml ("Research feed").

What it reads (all public, through official feeds or APIs; headlines, links and short abstracts only, never
article text, never anything behind a login or paywall):
  crypto news       Cointelegraph, Decrypt, Bitcoin Magazine, The Block, Blockworks, CryptoSlate, The Defiant (RSS)
                                                                                               every hour
  stock news        CNBC (markets, earnings, economy), WSJ, Bloomberg, Nasdaq, Seeking Alpha, Fox Business (RSS)
                                                                                               every hour
  official news     Federal Reserve (press releases, speeches, research notes), SEC, CFTC, ECB (RSS) every hour
  company filings   SEC EDGAR: 8-K, 10-Q and 10-K filings of the companies in the stock brain  every 3 hours
  economy numbers   FRED (St. Louis Fed): fed funds rate, Treasury yields, VIX, jobs, inflation every 12 hours
                    (any series FRED doesn't answer comes from its publisher: NY Fed, Treasury, Cboe, BLS)
  research papers   arXiv quantitative finance: crypto and stock trading papers                every 12 hours
  crypto market     CoinGecko: total market cap, volume, BTC and ETH dominance                  every 6 hours
  crypto mood       Crypto Fear & Greed index (alternative.me)                                  every 6 hours

Being polite: every news site's robots.txt is checked first and obeyed (the three data APIs, arXiv, SEC EDGAR
and CoinGecko, are services published for programs to use; for them we follow their API rules instead), there is at least a couple of seconds between
two requests to the same site, each source is only asked again once its interval has passed, and the
User-Agent names the crawler without any personal details. SEC EDGAR only answers programs that give a contact
in the User-Agent: set the repository variable SEC_USER_AGENT (e.g. "Twin Trend research feed you@example.com")
to switch company filings on. FRED often doesn't answer cloud servers; a free FRED API key in the secret
FRED_API_KEY makes it reliable, and without one each missing series is read from the agency that publishes it.

It's context, not signals: nothing here changes Twin Trend or the stock champion (vault/Rules/How the bot learns.md).

Writes:
  data/feed/headlines.csv, filings.csv, economy.csv, papers.csv, global.csv   machine-readable history
  data/feed/latest.json, status.json                                          for research.html and the desktop app
  vault/Feed/News YYYY-MM-DD.md       one note per day: crypto, stock and official headlines, linked to the brain
  vault/Feed/Company filings.md, Economy now.md, Research papers.md, Feed.md (the hub)

Run:  python bot/crawl.py            (only sources that are due)
      python bot/crawl.py --all      (every source now, ignoring the intervals)
"""
import csv
import json
import os
import re
import sys
import time
import xml.etree.ElementTree as ET
from collections import Counter
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path
from urllib.parse import urlsplit
from urllib.robotparser import RobotFileParser

import requests

sys.path.insert(0, str(Path(__file__).resolve().parent))
import autolink  # noqa: E402
import stocks_knowledge as SK  # noqa: E402
import vault_knowledge as K  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "feed"
VAULT = ROOT / "vault" / "Feed"
NOW = datetime.now(timezone.utc)
BOT = "TwinTrendResearchFeed"
UA = f"Mozilla/5.0 (compatible; {BOT}/2.0)"
SEC_UA = (os.environ.get("SEC_USER_AGENT") or "").strip() or UA
GAP = 2.0          # seconds between two requests to the same site
ENC = "utf-8"

# ---------- sources ----------
FEEDS = {  # name: (market, url). CoinDesk was dropped 2026-12-16: it answers every GitHub server with 429 (bot wall).
    "Cointelegraph": ("crypto", "https://cointelegraph.com/rss"),
    "Decrypt": ("crypto", "https://decrypt.co/feed"),
    "Bitcoin Magazine": ("crypto", "https://bitcoinmagazine.com/.rss/full/"),
    "The Block": ("crypto", "https://www.theblock.co/rss.xml"),
    "Blockworks": ("crypto", "https://blockworks.co/feed"),
    "CryptoSlate": ("crypto", "https://cryptoslate.com/feed/"),
    "The Defiant": ("crypto", "https://thedefiant.io/api/feed"),
    "CNBC Markets": ("stocks", "https://www.cnbc.com/id/15839069/device/rss/rss.html"),
    "CNBC Earnings": ("stocks", "https://www.cnbc.com/id/15839135/device/rss/rss.html"),
    "WSJ Markets": ("stocks", "https://feeds.a.dj.com/rss/RSSMarketsMain.xml"),
    "Bloomberg Markets": ("stocks", "https://feeds.bloomberg.com/markets/news.rss"),
    "Nasdaq": ("stocks", "https://www.nasdaq.com/feed/rssoutbound?category=Markets"),
    "Seeking Alpha": ("stocks", "https://seekingalpha.com/market_currents.xml"),
    "Fox Business": ("stocks", "https://moxie.foxbusiness.com/google-publisher/markets.xml"),
    "CNBC Economy": ("economy", "https://www.cnbc.com/id/20910258/device/rss/rss.html"),
    "Federal Reserve": ("official", "https://www.federalreserve.gov/feeds/press_all.xml"),
    "Fed speeches": ("official", "https://www.federalreserve.gov/feeds/speeches.xml"),
    "Fed research notes": ("official", "https://www.federalreserve.gov/feeds/feds_notes.xml"),
    "SEC": ("official", "https://www.sec.gov/news/pressreleases.rss"),
    "CFTC": ("official", "https://www.cftc.gov/RSS/RSSGP/rssgp.xml"),
    "ECB": ("official", "https://www.ecb.europa.eu/rss/press.html"),
}
MARKETS = {"crypto": "Crypto", "stocks": "Stocks", "economy": "Economy", "official": "Official releases"}
EVERY = {"feeds": 1, "EDGAR": 3, "FRED": 12, "arXiv": 12, "CoinGecko": 6, "FNG": 6}   # hours between visits

ARXIV = "https://export.arxiv.org/api/query?sortBy=submittedDate&sortOrder=descending&max_results=50&search_query="
ARXIV_Q = {
    "crypto": "(abs:bitcoin OR abs:cryptocurrency OR abs:crypto) AND "
              "(cat:q-fin.TR OR cat:q-fin.ST OR cat:q-fin.PM OR cat:q-fin.CP OR cat:q-fin.GN)",
    "stocks": "(abs:stock OR abs:equity OR abs:momentum OR abs:\"trend following\" OR abs:\"S&P 500\") AND "
              "(cat:q-fin.TR OR cat:q-fin.PM OR cat:q-fin.ST) ANDNOT (abs:bitcoin OR abs:cryptocurrency)",
}
GECKO = "https://api.coingecko.com/api/v3/global"
SEC_TICKERS = "https://www.sec.gov/files/company_tickers.json"
SEC_SUBMISSIONS = "https://data.sec.gov/submissions/CIK{:010d}.json"
FRED = "https://fred.stlouisfed.org/graph/fredgraph.csv?id={}&cosd={}"
FNG = "https://api.alternative.me/fng/?limit=1"
# when FRED doesn't answer (it often ignores cloud servers), the same numbers straight from the agency that publishes them
NYFED_EFFR = "https://markets.newyorkfed.org/api/rates/unsecured/effr/search.json?startDate={}&endDate={}"
TREASURY = ("https://home.treasury.gov/resource-center/data-chart-center/interest-rates/daily-treasury-rates.csv/{0}/all"
            "?type=daily_treasury_yield_curve&field_tdr_date_value={0}&page&_format=csv")
CBOE_VIX = "https://cdn.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv"
BLS = "https://api.bls.gov/publicAPI/v1/timeseries/data/{}"          # v1 needs no key (25 requests a day)
BLS_ID = {"UNRATE": "LNS14000000", "CPIAUCSL": "CUSR0000SA0"}        # the series FRED copies
FRED_API = "https://api.stlouisfed.org/fred/series/observations?series_id={}&api_key={}&file_type=json&observation_start={}"
# FRED series: (label, unit, vault note, how to read it)
SERIES = {
    "DFF": ("Fed funds rate", "%", "Fed funds rate", "the overnight rate the Fed sets"),
    "DGS2": ("2-year Treasury yield", "%", "Treasury bonds", "follows where markets think the Fed is heading"),
    "DGS10": ("10-year Treasury yield", "%", "Interest rates", "the anchor for mortgages and stock valuations"),
    "T10Y2Y": ("10-year minus 2-year", "pts", "Yield curve", "below 0 means the curve is inverted"),
    "VIXCLS": ("VIX", "", "VIX", "the stock market's fear gauge; 12-20 is calm"),
    "UNRATE": ("Unemployment rate", "%", "Recession", "a quick rise has come with every recession"),
    "CPIAUCSL": ("Inflation (CPI, past 12 months)", "%", "Inflation", "the Fed aims for about 2%"),
}

# 8-K item numbers in plain words
ITEMS = {
    "1.01": "signed a major agreement", "1.02": "ended a major agreement", "1.05": "cybersecurity incident",
    "2.01": "completed a purchase or sale", "2.02": "quarterly results", "2.03": "took on new debt",
    "2.05": "restructuring or layoff costs", "2.06": "wrote down assets", "3.01": "stock-listing notice",
    "3.03": "changed shareholder rights", "4.01": "changed auditor", "4.02": "past results can't be relied on",
    "5.02": "executive or board change", "5.03": "changed its bylaws", "5.07": "shareholder vote results",
    "7.01": "investor presentation or announcement", "8.01": "other news", "9.01": "attached documents",
}
FORMS = {"8-K": "news", "10-Q": "quarterly report", "10-K": "annual report"}

# words in a crypto headline -> the vault note it links to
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
# words in a stock, economy or official headline -> the vault note it links to (all notes exist in Stocks/ or Who/)
STOCK_TOPICS = {
    "Federal Reserve": r"\b(Fed|Federal Reserve|FOMC|central bank)\b",
    "Jerome Powell": r"\bPowell\b",
    "Rate hikes and cuts": r"\brate (hike|cut|increase|decrease)s?\b|\b(hikes?|cuts?) rates\b",
    "Interest rates": r"\b(interest rates?|borrowing costs?)\b",
    "Inflation": r"\b(inflation|CPI|PCE|consumer prices?|prices index)\b",
    "Recession": r"\brecession\w*\b",
    "Markets and the economy": r"\b(GDP|unemployment|jobless|payrolls?|jobs report|retail sales|consumer spending)\b",
    "Treasury bonds": r"\b(Treasur(y|ies)|bond yields?|10-year)\b",
    "Earnings": r"\b(earnings|quarterly results|profit|revenue|guidance)\b",
    "S&P 500": r"(S&P 500|S&P)",
    "Nasdaq-100": r"\bNasdaq\b",
    "Small caps": r"\b(Russell 2000|small[- ]caps?)\b",
    "VIX": r"\b(VIX|volatility)\b",
    "Gold": r"\bgold\b",
    "Commodities": r"\b(oil|crude|OPEC|commodit\w*|copper)\b",
    "Trade war (2018-2019)": r"\b(tariffs?|trade war)\b",
    "Stock buybacks": r"\bbuybacks?\b",
    "Dividends": r"\bdividends?\b",
    "Magnificent Seven": r"\b(Magnificent Seven|Mag 7|megacaps?)\b",
    "AI boom (2023-)": r"\b(AI|artificial intelligence)\b",
    "Bear market": r"\b(bear market|sell-?off|plunge\w*|crash\w*|slump\w*|correction)\b",
    "Bull market": r"\b(bull market|rall(y|ies|ied)|record high|all-time high)\b",
    "Warren Buffett": r"\bBuffett\b",
}
# names a headline uses for a company, when different from the note name. Short tickers (V, C, T, MA...) are
# only matched as $V-style cashtags, so a stray capital letter doesn't tag Visa.
ALIASES = {
    "GOOGL": ["Google", "Alphabet"], "META": ["Meta", "Facebook", "Instagram"], "BRK.B": ["Berkshire"],
    "JPM": ["JPMorgan", "JP Morgan"], "JNJ": ["Johnson & Johnson", "J&J"], "XOM": ["Exxon", "ExxonMobil"],
    "PG": ["Procter & Gamble", "P&G"], "MCD": ["McDonald's", "McDonald’s"], "DIS": ["Disney"],
    "AMD": ["AMD", "Advanced Micro Devices"], "GE": ["General Electric", "GE Aerospace", "GE Vernova"],
    "C": ["Citigroup", "Citi"], "T": ["AT&T"], "NEE": ["NextEra"], "UNH": ["UnitedHealth"],
    "LLY": ["Eli Lilly", "Lilly"], "WMT": ["Walmart"], "KO": ["Coca-Cola"],
}
# words in a paper's abstract -> concept notes, so a paper shows up next to the idea it studies
PAPER_CONCEPTS = {
    "Momentum": r"\bmomentum\b", "Trend following": r"\btrend[- ]following\b",
    "Mean reversion": r"\bmean[- ]reversion\b|\bmean[- ]reverting\b", "Volatility": r"\bvolatility\b",
    "Overfitting": r"\b(overfit\w*|data[- ]snooping|p-hacking)\b", "Factor investing": r"\bfactor (models?|investing|premi\w*|zoo)\b",
    "Risk parity": r"\brisk parity\b", "Market sentiment": r"\bsentiment\b", "Drawdown": r"\bdrawdowns?\b",
    "Kelly criterion": r"\bKelly\b", "Funding rates": r"\bfunding rates?\b", "On-chain data": r"\bon-chain\b",
    "Moving average": r"\bmoving averages?\b", "Sharpe ratio": r"\bSharpe\b", "Market regime": r"\bregimes?\b",
    "Backtesting": r"\bback-?test\w*\b", "Trading costs": r"\btransaction costs?\b|\btrading costs?\b",
}


def coin_patterns():
    pats = {}
    for tk, v in K.COINS.items():
        name = v[0]
        # tickers must be upper-case words (so "DOT" matches but "dot" doesn't); names any case
        pats[tk] = (re.compile(rf"\b{re.escape(tk)}\b"), re.compile(rf"\b{re.escape(name)}\b", re.I) if len(name) > 3 else None)
    return pats


def company_patterns():
    pats = {}
    for tk, v in SK.COMPANIES.items():
        names = ALIASES.get(tk) or [v[0].split(" (")[0]]
        alts = [re.escape(n) for n in names] + [rf"\${re.escape(tk)}"]
        if len(tk) >= 3 and "." not in tk:
            alts.append(re.escape(tk))
        pats[tk] = re.compile(r"(?<![\w$])(?:" + "|".join(alts) + r")(?![\w])")
    return pats


COINS = coin_patterns()
COMPANIES = company_patterns()
CO_NOTE = {tk: v[0] for tk, v in SK.COMPANIES.items()}       # ticker -> company note name


def tag(text, market):
    if market == "crypto":
        coins = [tk for tk, (a, b) in COINS.items() if a.search(text) or (b and b.search(text))]
        topics = [t for t, p in TOPICS.items() if re.search(p, text, 0 if t == "ETFs" else re.I)]
        return coins, [tk for tk, p in COMPANIES.items() if p.search(text)], topics
    coins = [tk for tk, (a, b) in COINS.items() if b and b.search(text)]       # only full coin names here
    cos = [tk for tk, p in COMPANIES.items() if p.search(text)]
    case = {"Federal Reserve", "VIX", "S&P 500", "AI boom (2023-)", "Nasdaq-100"}
    topics = [t for t, p in STOCK_TOPICS.items() if re.search(p, text, 0 if t in case else re.I)]
    return coins, cos, topics


# ---------- polite fetching ----------
_robots, _last = {}, {}
session = requests.Session()


def allowed(url, ua=UA):
    """robots.txt says we may fetch this URL. As in the robots.txt standard (RFC 9309), a robots.txt that can't be
    read (any 4xx answer) means no rules; the page itself then answers for the site."""
    p = urlsplit(url)
    host = f"{p.scheme}://{p.netloc}"
    if host not in _robots:
        rp = RobotFileParser()
        try:
            r = fetch(host + "/robots.txt", ua=ua, check=False, timeout=20)
            if 400 <= r.status_code < 500:
                rp.allow_all = True
            elif r.status_code >= 500:
                rp.disallow_all = True        # server trouble: the standard says assume everything is off-limits
            else:
                rp.parse(r.text.splitlines())
        except requests.RequestException:
            rp.allow_all = True       # robots.txt unreachable: the page itself will most likely fail too
        _robots[host] = rp
    return _robots[host].can_fetch(BOT, url)


def fetch(url, ua=UA, check=True, timeout=30, api=False):
    host = urlsplit(url).netloc
    if check and not api and not allowed(url, ua):
        raise PermissionError(f"robots.txt asks crawlers not to fetch {urlsplit(url).path}")
    wait = GAP - (time.monotonic() - _last.get(host, -99))
    if wait > 0:
        time.sleep(wait)
    _last[host] = time.monotonic()
    r = session.get(url, headers={"User-Agent": ua, "Accept-Encoding": "gzip, deflate"}, timeout=timeout)
    if check:
        r.raise_for_status()
    return r


# ---------- storage ----------
def read_csv(name):
    p = DATA / name
    if not p.exists():
        return []
    with p.open(newline="", encoding=ENC) as f:
        return list(csv.DictReader(f))


def write_csv(name, rows, fields):
    DATA.mkdir(parents=True, exist_ok=True)
    with (DATA / name).open("w", newline="", encoding=ENC) as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)


def write_note(name, text):
    (VAULT / name).write_text(autolink.link_first(text), encoding=ENC)   # pre-linked, so the hourly autolink leaves it alone


def clean(s):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s or "")).strip()


# ---------- readers ----------
def parse_time(s):
    if not s:
        return NOW
    try:
        return parsedate_to_datetime(s).astimezone(timezone.utc)
    except (TypeError, ValueError):
        pass
    try:
        return datetime.fromisoformat(s.strip().replace("Z", "+00:00")).astimezone(timezone.utc)
    except ValueError:
        return NOW


def read_feed(name, market, url):
    """RSS or Atom -> headline rows."""
    root = ET.fromstring(fetch(url).content)
    atom = "{http://www.w3.org/2005/Atom}"
    items = list(root.iter("item")) or list(root.iter(atom + "entry"))
    out = []
    for it in items:
        title = clean(it.findtext("title") or it.findtext(atom + "title"))
        link = (it.findtext("link") or "").strip()
        if not link:
            el = it.find(atom + "link")
            link = el.get("href", "") if el is not None else ""
        when = parse_time(it.findtext("pubDate") or it.findtext(atom + "updated") or it.findtext(atom + "published")
                          or it.findtext("{http://purl.org/dc/elements/1.1/}date"))
        if not title or not link.startswith("http"):
            continue
        if when > NOW + timedelta(hours=1):
            when = NOW
        coins, cos, topics = tag(title, market)
        out.append({"time": when.strftime("%Y-%m-%d %H:%M"), "source": name, "market": market, "title": title,
                    "link": link.split("?")[0] if market != "official" else link, "coins": " ".join(coins),
                    "companies": " ".join(cos), "topics": "; ".join(topics)})
    return out


def fetch_papers(which):
    ns = {"a": "http://www.w3.org/2005/Atom"}
    q = requests.utils.quote(ARXIV_Q[which], safe="():")
    root = ET.fromstring(fetch(ARXIV + q, timeout=60, api=True).content)
    out = []
    for e in root.findall("a:entry", ns):
        pid = e.findtext("a:id", "", ns).rsplit("/abs/", 1)[-1]
        summary = clean(e.findtext("a:summary", "", ns))
        concepts = [c for c, p in PAPER_CONCEPTS.items() if re.search(p, summary, re.I)]
        out.append({"id": pid, "date": e.findtext("a:published", "", ns)[:10], "market": which,
                    "title": clean(e.findtext("a:title", "", ns)),
                    "authors": ", ".join(a.findtext("a:name", "", ns) for a in e.findall("a:author", ns)[:4]),
                    "link": f"https://arxiv.org/abs/{pid}", "concepts": "; ".join(concepts[:5]),
                    "summary": summary[:400] + ("..." if len(summary) > 400 else "")})
    return out


def fetch_global():
    d = fetch(GECKO, api=True).json()["data"]
    return {"date": NOW.strftime("%Y-%m-%d"), "total_mcap_usd": round(d["total_market_cap"]["usd"]),
            "total_volume_usd": round(d["total_volume"]["usd"]),
            "btc_dominance": round(d["market_cap_percentage"]["btc"], 2),
            "eth_dominance": round(d["market_cap_percentage"]["eth"], 2),
            "mcap_change_24h": round(d.get("market_cap_change_percentage_24h_usd", 0), 2)}


def sec_ciks():
    """ticker -> SEC company number, cached for a month (one small download)."""
    p = DATA / "sec_ciks.json"
    if p.exists():
        c = json.loads(p.read_text(encoding=ENC))
        if c.get("updated", "") >= (NOW - timedelta(days=30)).strftime("%Y-%m-%d"):
            return c["ciks"]
    allc = fetch(SEC_TICKERS, ua=SEC_UA, api=True).json().values()
    by = {r["ticker"].upper(): int(r["cik_str"]) for r in allc}
    ciks = {tk: by[tk.replace(".", "-")] for tk in SK.COMPANIES if tk.replace(".", "-") in by}
    p.write_text(json.dumps({"updated": NOW.strftime("%Y-%m-%d"), "ciks": ciks}, indent=0), encoding=ENC)
    return ciks


class SwitchedOff(RuntimeError):
    pass


def fetch_filings(since):
    if SEC_UA == UA:
        raise SwitchedOff("off until the repository variable SEC_USER_AGENT gives SEC a contact (SEC's rule)")
    out, missing = [], []
    global GAP
    old_gap, GAP = GAP, 0.5          # SEC allows 10 requests a second; 2 a second is plenty
    try:
        for tk, cik in sec_ciks().items():
            try:
                rec = fetch(SEC_SUBMISSIONS.format(cik), ua=SEC_UA, api=True).json()["filings"]["recent"]
            except (requests.RequestException, ValueError, KeyError):
                missing.append(tk)
                continue
            for i, form in enumerate(rec["form"]):
                if form not in FORMS or rec["filingDate"][i] < since:
                    continue
                acc = rec["accessionNumber"][i]
                items = [x for x in (rec.get("items") or [""] * len(rec["form"]))[i].split(",") if x]
                what = "; ".join(ITEMS[x] for x in items if x in ITEMS and x != "9.01") if form == "8-K" else FORMS[form]
                out.append({"date": rec["filingDate"][i], "ticker": tk, "company": CO_NOTE[tk], "form": form,
                            "items": " ".join(items), "what": what or "other news", "id": acc,
                            "link": f"https://www.sec.gov/Archives/edgar/data/{cik}/{acc.replace('-', '')}/{rec['primaryDocument'][i]}"})
    finally:
        GAP = old_gap
    if missing and len(missing) > len(SK.COMPANIES) // 2:
        raise RuntimeError(f"{len(missing)} companies could not be read")
    return out


def fred_series(start, key):
    """FRED, series by series. Returns rows and the series it couldn't get. Gives up on FRED after the first
    timeout: when it ignores a cloud server it ignores every request, and each wait costs a minute."""
    rows, missing = [], []
    for sid in SERIES:
        if missing and not key:
            missing.append(sid)
            continue
        try:
            if key:   # the official API (free key): reliable from GitHub's servers too
                obs = fetch(FRED_API.format(sid, key, start), timeout=60, api=True).json()["observations"]
                rows += [{"series": sid, "date": o["date"], "value": o["value"]} for o in obs if o["value"] not in ("", ".")]
            else:
                rd = csv.reader(fetch(FRED.format(sid, start), timeout=45).text.splitlines())
                next(rd, None)
                rows += [{"series": sid, "date": d, "value": v} for d, v in rd if v not in ("", ".")]
                time.sleep(1)
        except (requests.RequestException, ValueError, KeyError):
            missing.append(sid)
    return rows, missing


def us_date(s):
    m, d, y = s.strip().split("/")
    return f"{int(y):04d}-{int(m):02d}-{int(d):02d}"


def from_publishers(missing, start):
    """The same numbers FRED republishes, read from the agencies that make them (all free, no key).
    -> rows, series it got, errors."""
    rows, got, errs = [], [], []

    def effr():               # the fed funds rate is the New York Fed's EFFR
        d = fetch(NYFED_EFFR.format(start, NOW.strftime("%Y-%m-%d")), api=True).json()["refRates"]
        return [{"series": "DFF", "date": r["effectiveDate"], "value": f"{r['percentRate']:.2f}"} for r in d]

    def treasury():           # Treasury's daily par yield curve (what FRED's DGS series copy)
        out = []
        for year in range(int(start[:4]), NOW.year + 1):
            for r in csv.DictReader(fetch(TREASURY.format(year), api=True).text.splitlines()):
                if r.get("2 Yr") and r.get("10 Yr"):
                    day, y2, y10 = us_date(r["Date"]), float(r["2 Yr"]), float(r["10 Yr"])
                    out += [{"series": "DGS2", "date": day, "value": f"{y2:.2f}"},
                            {"series": "DGS10", "date": day, "value": f"{y10:.2f}"},
                            {"series": "T10Y2Y", "date": day, "value": f"{y10 - y2:.2f}"}]
        return out

    def vix():                # Cboe's own daily VIX closes
        return [{"series": "VIXCLS", "date": us_date(r["DATE"]), "value": f"{float(r['CLOSE']):.2f}"}
                for r in csv.DictReader(fetch(CBOE_VIX, api=True).text.splitlines()) if us_date(r["DATE"]) >= start]

    def bls(sid):             # BLS: jobs and inflation (v1 gives the last three years)
        d = fetch(BLS.format(BLS_ID[sid]), api=True).json()
        if d.get("status") != "REQUEST_SUCCEEDED":
            raise RuntimeError(" ".join(d.get("message") or [])[:120])
        return [{"series": sid, "date": f"{o['year']}-{o['period'][1:]}-01", "value": o["value"]}
                for o in d["Results"]["series"][0]["data"]
                if o["period"].startswith("M") and o["period"] != "M13" and o["value"] not in ("", "-")]

    jobs = [("NY Fed", ["DFF"], effr), ("Treasury", ["DGS2", "DGS10", "T10Y2Y"], treasury), ("Cboe", ["VIXCLS"], vix),
            ("BLS", ["UNRATE"], lambda: bls("UNRATE")), ("BLS", ["CPIAUCSL"], lambda: bls("CPIAUCSL"))]
    for who, sids, job in jobs:
        want = [x for x in sids if x in missing]
        if not want:
            continue
        try:
            rows += [r for r in job() if r["series"] in want]
            got.append(who)
        except Exception as e:  # one agency down shouldn't lose the others
            errs.append(f"{who}: {str(e)[:80]}")
    return rows, got, errs


def fetch_economy():
    """-> rows, where they came from. FRED first; whatever it doesn't answer comes from the publisher."""
    start = (NOW - timedelta(days=800)).strftime("%Y-%m-%d")
    key = (os.environ.get("FRED_API_KEY") or "").strip()
    rows, missing = fred_series(start, key)
    via = ["FRED"] if rows else []
    errs = []
    if missing:
        more, got, errs = from_publishers(missing, start)
        rows += more
        via += list(dict.fromkeys(got))
    if not rows:
        raise RuntimeError("FRED didn't answer; " + "; ".join(errs))
    return rows, " + ".join(via) + (f" (missing: {'; '.join(errs)})" if errs else "")


def fetch_fng():
    d = fetch(FNG, api=True).json()["data"][0]
    return {"fear_greed": int(d["value"]), "fear_greed_label": d["value_classification"]}


# ---------- run bookkeeping ----------
def load_status():
    p = DATA / "status.json"
    try:
        s = json.loads(p.read_text(encoding=ENC))
    except (OSError, ValueError):
        return {}
    return s.get("sources", {})


def due(st, name, hours, force):
    last = st.get(name, {}).get("tried", "")
    return force or not last or last <= (NOW - timedelta(hours=hours, minutes=-10)).isoformat(timespec="seconds")


def record(st, name, ok, items=None, error=None, via=None, off=False):
    e = st.setdefault(name, {})
    e["tried"] = NOW.isoformat(timespec="seconds")
    e["ok"] = ok
    e.pop("off", None)
    e.pop("via", None)
    if off:
        e["off"] = True          # switched off on purpose (needs a setting), not broken
    if ok:
        e["last_ok"] = e["tried"]
        e["items"] = items
        if via:
            e["via"] = via
        e.pop("error", None)
    else:
        msg = re.sub(r"api_key=[^&\s]+", "api_key=***", str(error))      # never write a key into the public repo
        e["error"] = msg[:200]


# ---------- vault notes ----------
def links(names, fmt=lambda n: n):
    return " · ".join(f"[[{fmt(n)}]]" for n in names)


def topic_link(t):
    return TOPIC_LINK.get(t, t)


def esc(s):
    return s.replace("[", "(").replace("]", ")")


def row_tags(r):
    tags = [f"[[{c}]]" for c in r.get("coins", "").split()]
    tags += [f"[[{CO_NOTE[t]}]]" for t in r.get("companies", "").split() if t in CO_NOTE]
    return (" · " + " ".join(tags)) if tags else ""


def day_note(day, rows):
    rows = sorted(rows, key=lambda r: r["time"], reverse=True)
    coins = Counter(c for r in rows for c in r["coins"].split())
    cos = Counter(c for r in rows for c in r.get("companies", "").split() if c in CO_NOTE)
    topics = Counter(t for r in rows for t in r["topics"].split("; ") if t)
    parts = []
    for m, label in MARKETS.items():
        sub = [r for r in rows if (r.get("market") or "crypto") == m]
        if sub:
            parts.append(f"## {label} ({len(sub)})\n" + "\n".join(
                f"- {r['time'][11:]} · {r['source']}: [{esc(r['title'])}]({r['link']}){row_tags(r)}" for r in sub))
    text = f"""---
type: news
date: {day}
headlines: {len(rows)}
tags: [news]
---
# News {day}

{len(rows)} headlines gathered automatically by the research crawler (times UTC): crypto and stock news, and releases from the Fed, the SEC, the CFTC and the ECB. Headlines and links only: open a link to read the story.

**Coins in the news:** {", ".join(f"[[{c}]] ({n})" for c, n in coins.most_common(10)) or "none"}
**Companies in the news:** {", ".join(f"[[{CO_NOTE[c]}]] ({n})" for c, n in cos.most_common(10)) or "none"}
**Topics:** {", ".join(f"[[{topic_link(t)}]] ({n})" for t, n in topics.most_common()) or "none"}

{(chr(10) * 2).join(parts)}

All days: [[Feed]] · Today's market: [[Market now]] · Economy: [[Economy now]]
"""
    write_note(f"News {day}.md", text)


def papers_note(papers):
    def block(ps):
        return "\n\n".join(f"### [{esc(p['title'])}]({p['link']})\n{p['date']} · {p['authors']}"
                           + (f" · about {links([c for c in p.get('concepts', '').split('; ') if c])}" if p.get("concepts") else "")
                           + f"\n> {p['summary']}" for p in ps)
    papers = sorted(papers, key=lambda p: p["date"], reverse=True)
    cr = [p for p in papers if (p.get("market") or "crypto") == "crypto"][:40]
    st = [p for p in papers if p.get("market") == "stocks"][:40]
    write_note("Research papers.md", f"""---
type: feed
tags: [feed, research]
---
# Research papers

The newest papers on trading and markets from [arXiv](https://arxiv.org) (quantitative finance), gathered automatically twice a day. Each one links to the idea it studies, so the concept notes (and the agents that use them) can find it. Worth a look when an idea could be tested: add it to the [[Ideas inbox]].

Careful: a paper's backtest isn't proof. Most published trading results fade out of sample ([[Overfitting]], [[Lesson - Great backtests can be fake]]).

## Stocks
{block(st) or "None yet."}

## Crypto
{block(cr) or "None yet."}

Back to [[Feed]]
""")


def filings_note(filings):
    fl = sorted(filings, key=lambda f: (f["date"], f["ticker"]), reverse=True)
    recent = [f for f in fl if f["date"] >= (NOW - timedelta(days=45)).strftime("%Y-%m-%d")]
    by = Counter(f["ticker"] for f in recent)
    rows = "\n".join(f"| {f['date']} | [[{f['company']}]] | {f['form']} | [{f['what']}]({f['link']}) |" for f in recent[:150])
    write_note("Company filings.md", f"""---
type: feed
updated: {NOW.strftime("%Y-%m-%d %H:%M")} UTC
tags: [feed, stocks]
---
# Company filings

What the companies in the [[Stock market web]] have officially told the SEC in the last 45 days, read from [SEC EDGAR](https://www.sec.gov/edgar/search/) every few hours. An **8-K** is news the company must report within days (results, a new CEO, a big deal); a **10-Q** is the quarterly report and a **10-K** the annual one.

Filings are facts, not forecasts. Prices usually react within minutes, long before an hourly crawler sees them, so they're here to explain moves, not to trade on ([[Earnings]], [[Survivorship bias]]).

**Busiest filers:** {", ".join(f"[[{CO_NOTE[t]}]] ({n})" for t, n in by.most_common(8)) or "none yet"}

| Filed | Company | Form | What it says |
|---|---|---|---|
{rows or "| none yet | | | |"}

Full history: `data/feed/filings.csv`. Back to [[Feed]]
""")


def econ_table(econ):
    """latest value, a month and a year earlier, per series (CPI turned into a 12-month change)."""
    by = {}
    for r in econ:
        by.setdefault(r["series"], []).append((r["date"], float(r["value"])))
    out = {}
    for sid, pts in by.items():
        pts.sort()
        if sid == "CPIAUCSL":
            pts = [(d, (v / pts[i - 12][1] - 1) * 100) for i, (d, v) in enumerate(pts) if i >= 12]
        if not pts:
            continue
        d, v = pts[-1]

        def ago(days):
            cut = (datetime.fromisoformat(d) - timedelta(days=days)).strftime("%Y-%m-%d")
            older = [x for x in pts if x[0] <= cut]
            return older[-1][1] if older else None
        out[sid] = {"date": d, "value": round(v, 2), "month": ago(30), "year": ago(365)}
    return out


def economy_note(tab):
    def f(x, unit):
        return "–" if x is None else f"{x:.2f}{unit}"
    rows = "\n".join(f"| [[{SERIES[s][2]}\\|{SERIES[s][0]}]] | **{f(t['value'], SERIES[s][1])}** | {f(t['month'], SERIES[s][1])} | "
                     f"{f(t['year'], SERIES[s][1])} | {t['date']} | {SERIES[s][3]} |" for s, t in ((s, tab[s]) for s in SERIES if s in tab))
    curve = tab.get("T10Y2Y")
    read = ""
    if curve:
        read = ("The yield curve is **inverted** (short rates above long ones), which has often come before a [[Recession]]."
                if curve["value"] < 0 else "The yield curve is **normal** (long rates above short ones).")
    vix = tab.get("VIXCLS")
    if vix:
        read += (" The [[VIX]] is **high**: traders expect big swings." if vix["value"] >= 25 else
                 " The [[VIX]] is in its **calm** range." if vix["value"] < 20 else " The [[VIX]] is a little **elevated**.")
    write_note("Economy now.md", f"""---
type: feed
updated: {NOW.strftime("%Y-%m-%d %H:%M")} UTC
tags: [feed, stocks, macro]
---
# Economy now

The numbers the stock market watches most, from [FRED](https://fred.stlouisfed.org) (the St. Louis Fed's public database), refreshed twice a day. When FRED doesn't answer, each number comes straight from the agency that publishes it (New York Fed, Treasury, Cboe, Bureau of Labor Statistics). Context for the [[Markets and the economy]] notes; the stock agents don't trade on them.

{read.strip()}

| Number | Latest | A month ago | A year ago | As of | How to read it |
|---|---|---|---|---|---|
{rows or "| not available yet | | | | | |"}

History: `data/feed/economy.csv`. Back to [[Feed]] · [[Federal Reserve]] · [[Rate hikes and cuts]]
""")


def hub(headlines, glob, filings, econ_tab, papers, st):
    days = sorted({r["time"][:10] for r in headlines}, reverse=True)
    wk = (NOW - timedelta(days=7)).strftime("%Y-%m-%d")
    prev = (NOW - timedelta(days=14)).strftime("%Y-%m-%d")

    def count(field, lo, hi="9999", split=" "):
        return Counter(x for r in headlines if lo <= r["time"][:10] < hi for x in (r.get(field) or "").split(split) if x)
    last, before = count("coins", wk), count("coins", prev, wk)
    cl, cb = count("companies", wk), count("companies", prev, wk)
    tl, tb = count("topics", wk, split="; "), count("topics", prev, wk, split="; ")
    rows = "\n".join(f"| [[{c}]] | {n} | {before.get(c, 0)} |" for c, n in last.most_common(12))
    crows = "\n".join(f"| [[{CO_NOTE[c]}]] | {n} | {cb.get(c, 0)} |" for c, n in cl.most_common(12) if c in CO_NOTE)
    trows = "\n".join(f"| [[{topic_link(t).replace('|', chr(92) + '|')}]] | {n} | {tb.get(t, 0)} |" for t, n in tl.most_common(20))
    g = glob[-1] if glob else None
    gtxt = (f"- Total crypto market cap: ${float(g['total_mcap_usd']) / 1e12:.2f} trillion ({float(g['mcap_change_24h']):+.1f}% in 24 hours)\n"
            f"- [[BTC]] dominance: {float(g['btc_dominance']):.1f}% · [[ETH]] dominance: {float(g['eth_dominance']):.1f}%"
            + (f"\n- Crypto Fear & Greed index: {g['fear_greed']} of 100 ({g.get('fear_greed_label', '')}), see [[Market sentiment]]"
               if g.get("fear_greed") else "")) if g else "Not available yet."
    etxt = "\n".join(f"- {SERIES[s][0]}: {econ_tab[s]['value']:.2f}{SERIES[s][1]}" for s in SERIES if s in econ_tab) or "Not available yet."
    official = sorted([r for r in headlines if r.get("market") == "official"], key=lambda r: r["time"], reverse=True)[:10]
    otxt = "\n".join(f"- {r['time'][:10]} · {r['source']}: [{esc(r['title'])}]({r['link']})" for r in official) or "None yet."
    ftxt = "\n".join(f"- {f['date']} · [[{f['company']}]] {f['form']}: [{f['what']}]({f['link']})"
                     for f in sorted(filings, key=lambda f: f["date"], reverse=True)[:8]) or "None yet."
    stt = "\n".join(f"| {k} | {'ok' if v.get('ok') else 'off' if v.get('off') else 'failed'} | {(v.get('last_ok') or 'never')[:16].replace('T', ' ')} | "
                    f"{v.get('items', '') if v.get('ok') else esc(v.get('error', ''))[:90].replace('|', '/')} |" for k, v in sorted(st.items()))
    write_note("Feed.md", f"""---
type: feed
updated: {NOW.strftime("%Y-%m-%d %H:%M")} UTC
tags: [feed]
---
# Feed

What the research crawler found. It runs every hour with the bots, on the Windows PC when it's on and on GitHub's servers when it's off, and reads only public feeds and official sources. It's **context, not signals**: nothing here changes [[Twin Trend]] or the stock champion ([[How the bot learns]], [[How the stock side learns]]). A pattern worth testing goes in the [[Ideas inbox]].

## Economy now ([[Economy now|details]])
{etxt}

## The whole crypto market (CoinGecko)
{gtxt}

## Latest official releases (Fed, SEC, CFTC, ECB)
{otxt}

## Latest company filings ([[Company filings|all]])
{ftxt}

## Companies in the news (headline count)
| Company | Last 7 days | 7 days before |
|---|---|---|
{crows or "| none yet | | |"}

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

Older days stay in this folder. Machine-readable copies are in `data/feed/`.

## Research
- [[Research papers]]: {sum(1 for p in papers if p.get("market") == "stocks")} stock and {sum(1 for p in papers if (p.get("market") or "crypto") == "crypto")} crypto trading papers from arXiv

## Sources
| Source | Status | Last success (UTC) | Items or error |
|---|---|---|---|
{stt}

Back to [[Home]]
""")


def latest_json(headlines, filings, econ_tab, papers, glob, st):
    cut = (NOW - timedelta(days=7)).strftime("%Y-%m-%d")
    hl = sorted([r for r in headlines if r["time"][:10] >= cut], key=lambda r: r["time"], reverse=True)[:500]
    out = {
        "updated": NOW.isoformat(timespec="seconds"),
        "headlines": [{k: r.get(k, "") for k in ("time", "source", "market", "title", "link", "coins", "companies", "topics")}
                      | {"market": r.get("market") or "crypto"} for r in hl],
        "company_names": CO_NOTE,
        "filings": sorted(filings, key=lambda f: f["date"], reverse=True)[:80],
        "economy": [{"id": s, "label": SERIES[s][0], "unit": SERIES[s][1], "hint": SERIES[s][3], **econ_tab[s]} for s in SERIES if s in econ_tab],
        "papers": sorted(papers, key=lambda p: p["date"], reverse=True)[:60],
        "crypto_market": glob[-1] if glob else None,
        "sources": st,
        "counts": {"headlines": len(headlines), "filings": len(filings), "papers": len(papers)},
    }
    (DATA / "latest.json").write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")), encoding=ENC)


def main(force=False):
    VAULT.mkdir(parents=True, exist_ok=True)
    DATA.mkdir(parents=True, exist_ok=True)
    st = load_status()
    known = set(FEEDS) | {"_feeds", "SEC EDGAR filings", "FRED economy numbers", "arXiv papers", "CoinGecko", "Fear & Greed index"}
    st = {k: v for k, v in st.items() if k in known}
    log = []

    old = read_csv("headlines.csv")
    seen = {r["link"] for r in old}
    new = []
    if due(st, "_feeds", EVERY["feeds"], force):
        st.setdefault("_feeds", {})["tried"] = NOW.isoformat(timespec="seconds")
        for name, (market, url) in FEEDS.items():
            try:
                got = read_feed(name, market, url)
                new += [r for r in got if r["link"] not in seen and not seen.add(r["link"])]
                record(st, name, True, len(got))
            except Exception as e:  # one broken feed shouldn't stop the others
                record(st, name, False, error=e)
    headlines = sorted(old + new, key=lambda r: r["time"])
    write_csv("headlines.csv", headlines, ["time", "source", "market", "title", "link", "coins", "companies", "topics"])
    log.append(f"headlines +{len(new)}")

    filings = read_csv("filings.csv")
    if due(st, "SEC EDGAR filings", EVERY["EDGAR"], force):
        try:
            since = (NOW - timedelta(days=45)).strftime("%Y-%m-%d")
            ids = {f["id"] for f in filings}
            got = [f for f in fetch_filings(since) if f["id"] not in ids]
            filings += got
            record(st, "SEC EDGAR filings", True, len(got))
            log.append(f"filings +{len(got)}")
        except Exception as e:
            record(st, "SEC EDGAR filings", False, error=e, off=isinstance(e, SwitchedOff))
    write_csv("filings.csv", sorted(filings, key=lambda f: (f["date"], f["ticker"])),
              ["date", "ticker", "company", "form", "items", "what", "id", "link"])

    econ = read_csv("economy.csv")
    if due(st, "FRED economy numbers", EVERY["FRED"], force):
        try:
            got, via = fetch_economy()
            keys = {(r["series"], r["date"]) for r in got}
            econ = [r for r in econ if (r["series"], r["date"]) not in keys] + got
            econ.sort(key=lambda r: (r["series"], r["date"]))
            write_csv("economy.csv", econ, ["series", "date", "value"])
            record(st, "FRED economy numbers", True, len({r["series"] for r in got}), via=via)
        except Exception as e:
            record(st, "FRED economy numbers", False, error=e)
    econ_tab = econ_table(econ)

    papers = read_csv("papers.csv")
    if due(st, "arXiv papers", EVERY["arXiv"], force):
        pids = {p["id"] for p in papers}
        try:
            n = 0
            for i, which in enumerate(ARXIV_Q):
                if i:
                    time.sleep(5)                     # arXiv asks for at least 3 seconds between calls
                got = [p for p in fetch_papers(which) if p["id"] not in pids and not pids.add(p["id"])]
                papers += got
                n += len(got)
            record(st, "arXiv papers", True, n)
            log.append(f"papers +{n}")
        except Exception as e:
            record(st, "arXiv papers", False, error=e)
    write_csv("papers.csv", papers, ["id", "date", "market", "title", "authors", "link", "concepts", "summary"])

    glob = read_csv("global.csv")
    if due(st, "CoinGecko", EVERY["CoinGecko"], force):
        try:
            g = fetch_global()
            same = [r for r in glob if r["date"] == g["date"]]
            g = {**(same[-1] if same else {}), **g}      # keep today's Fear & Greed reading
            glob = [r for r in glob if r["date"] != g["date"]] + [g]
            write_csv("global.csv", glob, list(dict.fromkeys(k for r in glob for k in r)))
            record(st, "CoinGecko", True, 1)
        except Exception as e:
            record(st, "CoinGecko", False, error=e)
    if glob and due(st, "Fear & Greed index", EVERY["FNG"], force):
        try:
            glob[-1] = {**glob[-1], **fetch_fng()}
            fields = list(dict.fromkeys(k for r in glob for k in r))
            write_csv("global.csv", glob, fields)
            record(st, "Fear & Greed index", True, 1)
        except Exception as e:
            record(st, "Fear & Greed index", False, error=e)

    for day in {r["time"][:10] for r in new}:          # rewrite only the days that got new headlines
        day_note(day, [r for r in headlines if r["time"][:10] == day])
    papers_note(papers)
    filings_note(filings)
    economy_note(econ_tab)
    shown = {k: v for k, v in st.items() if not k.startswith("_")}
    hub(headlines, glob, filings, econ_tab, papers, shown)
    latest_json(headlines, filings, econ_tab, papers, glob, shown)
    (DATA / "status.json").write_text(json.dumps({"updated": NOW.isoformat(timespec="seconds"), "sources": st}, indent=1), encoding=ENC)
    failed = [k for k, v in shown.items() if not v.get("ok")]
    print("crawl: " + ", ".join(log) + (f" | failed: {', '.join(failed)}" if failed else " | all sources ok"))


if __name__ == "__main__":
    main(force="--all" in sys.argv)
