#!/usr/bin/env python3
"""从 kuxai.com (AIHub) 抓某个号的全部收录文章 —— 走破解的后端 API。
接口: https://api.kuxai.com/api/v1/kol/articles?kolId=N&pageNumber=P  (每页20,无需登录)
亮点: 带 stat_view 阅读数 / stat_approve 点赞,可直接筛真爆款。
用法: python3 scripts/fetch_jiqizhixin_kuxai.py 100 jiqizhixin   # 机器之心 kolId=100,量子位=102
输出: kuxai_<slug>.jsonl(全字段) + kuxai_<slug>.txt(纯标题) + kuxai_<slug>_byviews.tsv(按阅读排序)
"""
import json, time, sys, urllib.request, os, ssl

SSLCTX = ssl._create_unverified_context()  # kuxai 证书过期,跳过校验
KID, SLUG = sys.argv[1], sys.argv[2]
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"
OUT = os.path.dirname(os.path.abspath(__file__))

def fetch(page):
    url = f"https://api.kuxai.com/api/v1/kol/articles?kolId={KID}&pageNumber={page}"
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Origin": "https://www.kuxai.com", "Referer": "https://www.kuxai.com/"})
    with urllib.request.urlopen(req, timeout=30, context=SSLCTX) as r:
        return json.load(r)["data"]

def ymd(ms):
    if not ms: return ""
    try: return time.strftime("%Y-%m-%d", time.localtime(ms/1000))
    except Exception: return ""

rows, page, count = [], 1, None
while True:
    try:
        d = fetch(page)
    except Exception as e:
        print(f"page {page} err: {e}; retry 3s", file=sys.stderr); time.sleep(3); continue
    count = d["count"]; rs = d["rows"]
    if not rs: break
    for a in rs:
        rows.append({
            "date": ymd(a.get("publish_time")),
            "title": (a.get("title") or "").strip(),
            "views": a.get("stat_view") or 0,
            "likes": a.get("stat_approve") or 0,
            "url": a.get("original_url") or f"https://www.kuxai.com/article/{a['id']}",
        })
    print(f"page {page}: +{len(rs)} (累计 {len(rows)}/{count})", file=sys.stderr)
    if len(rows) >= count or len(rs) < 20: break
    page += 1; time.sleep(0.4)

# 去重(按标题)
seen, uniq = set(), []
for r in rows:
    if r["title"] in seen or not r["title"]: continue
    seen.add(r["title"]); uniq.append(r)

with open(f"{OUT}/kuxai_{SLUG}.jsonl", "w") as f:
    for r in uniq: f.write(json.dumps(r, ensure_ascii=False) + "\n")
with open(f"{OUT}/kuxai_{SLUG}.txt", "w") as f:
    for r in uniq: f.write(r["title"] + "\n")
with open(f"{OUT}/kuxai_{SLUG}_byviews.tsv", "w") as f:
    f.write("views\tlikes\tdate\ttitle\n")
    for r in sorted(uniq, key=lambda x: x["views"], reverse=True):
        f.write(f"{r['views']}\t{r['likes']}\t{r['date']}\t{r['title']}\n")

dates = [r["date"] for r in uniq if r["date"]]
print(f"\n✅ kol {KID} ({SLUG}): {len(uniq)} 条, {min(dates) if dates else '?'} ~ {max(dates) if dates else '?'}")
