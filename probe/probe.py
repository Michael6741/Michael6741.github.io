import json, subprocess, sys
sys.path.insert(0, "bot")
r = subprocess.run([sys.executable, "bot/crawl.py", "--all"], capture_output=True, text=True)
print(r.stdout[-2000:], r.stderr[-3000:])
st = json.load(open("data/feed/status.json", encoding="utf-8"))["sources"]
for k, v in sorted(st.items()):
    print(f"{k:28} ok={v.get('ok')} items={v.get('items')} via={v.get('via')} off={v.get('off')} err={v.get('error','')[:140]}")
import crawl
from datetime import timedelta
start = (crawl.NOW - timedelta(days=800)).strftime("%Y-%m-%d")
rows, got, errs = crawl.from_publishers(list(crawl.SERIES), start)
print("fallback got", got, "errs", errs)
tab = crawl.econ_table(rows)
for k, v in tab.items():
    print("fallback", k, v)
print(open("vault/Feed/Feed.md", encoding="utf-8").read()[:1500])
