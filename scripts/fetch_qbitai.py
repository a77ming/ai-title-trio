#!/usr/bin/env python3
"""抓取量子位(qbitai.com)近2年文章标题 —— 走 WordPress REST API。
API 直连无反爬,每页100条,按日期倒序。抓到早于 SINCE 的就停。
输出: qbitai_titles.jsonl (date/title/link) + qbitai_titles.txt (纯标题)
"""
import json, time, sys, urllib.request, html, os

SINCE = "2024-06-01"            # 近2年起点
BASE = "https://www.qbitai.com/wp-json/wp/v2/posts"
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"
OUT = os.path.dirname(os.path.abspath(__file__))

def get(page):
    url = f"{BASE}?per_page=100&page={page}&_fields=date,link,title&orderby=date&order=desc"
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Referer": "https://www.qbitai.com/"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)

rows = []
page = 1
while True:
    try:
        data = get(page)
    except Exception as e:
        print(f"page {page} err: {e}; retry in 3s", file=sys.stderr); time.sleep(3); continue
    if not data:
        break
    stop = False
    for x in data:
        date = x["date"][:10]
        title = html.unescape(x["title"]["rendered"]).strip()
        if date < SINCE:
            stop = True; continue
        rows.append({"date": date, "title": title, "link": x["link"]})
    print(f"page {page}: +{len(data)} (累计 {len(rows)}) 最早 {data[-1]['date'][:10]}", file=sys.stderr)
    if stop or len(data) < 100:
        break
    page += 1
    time.sleep(0.6)

# 去重(按 link)
seen, uniq = set(), []
for r in rows:
    if r["link"] in seen: continue
    seen.add(r["link"]); uniq.append(r)

with open(f"{OUT}/qbitai_titles.jsonl", "w") as f:
    for r in uniq:
        f.write(json.dumps(r, ensure_ascii=False) + "\n")
with open(f"{OUT}/qbitai_titles.txt", "w") as f:
    for r in uniq:
        f.write(r["title"] + "\n")

print(f"\n✅ 量子位: {len(uniq)} 条标题, {uniq[-1]['date']} ~ {uniq[0]['date']}")
