import requests, time, sys
UA = "Mozilla/5.0 (compatible; TwinTrendResearchFeed/2.0)"
urls = """https://www.coindesk.com/arc/outboundfeeds/rss/
https://www.coindesk.com/arc/outboundfeeds/rss/?outputType=xml
https://www.coindesk.com/robots.txt
https://www.theblock.co/rss.xml
https://cryptoslate.com/feed/
https://thedefiant.io/api/feed
https://blockworks.co/feed
https://cryptonews.com/news/feed/
https://beincrypto.com/feed/
https://www.newsbtc.com/feed/
https://bitcoinist.com/feed/
https://u.today/rss
https://cryptopotato.com/feed/
https://finance.yahoo.com/news/rssindex
https://feeds.a.dj.com/rss/RSSMarketsMain.xml
https://www.investing.com/rss/news.rss
https://feeds.bloomberg.com/markets/news.rss
https://www.cnbc.com/id/15839135/device/rss/rss.html
https://www.cnbc.com/id/10000664/device/rss/rss.html
https://www.cnbc.com/id/19854910/device/rss/rss.html
https://seekingalpha.com/market_currents.xml
https://moxie.foxbusiness.com/google-publisher/markets.xml
https://www.nasdaq.com/feed/rssoutbound?category=Markets
https://www.ecb.europa.eu/rss/press.html
https://www.cftc.gov/RSS/RSSGP/rssgp.xml
https://home.treasury.gov/news/press-releases/feed
https://www.federalreserve.gov/feeds/feds_notes.xml
https://fred.stlouisfed.org/graph/fredgraph.csv?id=DFF&cosd=2026-11-01
https://api.stlouisfed.org/fred/series/observations?series_id=DFF&api_key=abcdefghijklmnopqrstuvwxyz123456&file_type=json
https://home.treasury.gov/resource-center/data-chart-center/interest-rates/pages/xml?data=daily_treasury_yield_curve&field_tdr_date_value_month=202612
https://home.treasury.gov/resource-center/data-chart-center/interest-rates/daily-treasury-rates.csv/2026/all?type=daily_treasury_yield_curve&field_tdr_date_value=2026&page&_format=csv
https://cdn.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv
https://markets.newyorkfed.org/api/rates/unsecured/effr/last/30.json
https://api.bls.gov/publicAPI/v1/timeseries/data/LNS14000000
https://api.bls.gov/publicAPI/v1/timeseries/data/CUUR0000SA0
https://api.alternative.me/fng/?limit=3
https://api.coingecko.com/api/v3/global
https://mempool.space/api/v1/fees/recommended
https://www.sec.gov/news/pressreleases.rss""".split()
for u in urls:
    t = time.time()
    try:
        r = requests.get(u, headers={"User-Agent": UA}, timeout=40)
        print(f"{r.status_code} {len(r.content):>8} {time.time()-t:5.1f}s {u} | {r.text[:120]!r}")
    except Exception as e:
        print(f"ERR {type(e).__name__} {time.time()-t:5.1f}s {u} {str(e)[:100]}")
    sys.stdout.flush()
