#!/usr/bin/env python3
"""标题规律蒸馏 —— 输入纯标题 txt,输出统计特征。
不依赖分词库:用字符 n-gram 高频子串 + 关键词词典 + 结构特征。
用法: python3 analyze.py qbitai_titles.txt 量子位
"""
import sys, re, json
from collections import Counter

path, name = sys.argv[1], sys.argv[2]
titles = [l.strip() for l in open(path) if l.strip()]
N = len(titles)

# 爆款情绪/时效词典
HOOK = ["刚刚","突然","официально","官宣","重磅","首个","首次","第一个","史上","最强","最大","最新","最快",
        "开源","免费","暴涨","碾压","炸","王炸","震惊","爆","登顶","超越","打败","秒杀","一夜","狂","疯",
        "卷","杀","屠榜","霸榜","逆袭","遥遥领先","断崖","彻底","终于","竟然","居然","没想到","原来",
        "刷屏","刷爆","破纪录","天花板","顶级","炸裂","离谱","逆天","硬刚","叫板","死磕","出手","下场"]
# 大厂 / 人物
ENTITY = ["OpenAI","谷歌","Google","微软","英伟达","NVIDIA","Meta","苹果","Apple","马斯克","奥特曼","Altman",
          "黄仁勋","李飞飞","Karpathy","卡帕西","华为","阿里","腾讯","字节","百度","DeepSeek","Qwen","通义",
          "Claude","Anthropic","GPT","Gemini","Llama","豆包","Kimi","月之暗面","智谱","商汤","科大讯飞","小米",
          "特斯拉","Sora","ChatGPT","清华","北大","MIT","斯坦福","伯克利"]

def pct(n): return f"{100*n/N:.1f}%"

# 结构特征
has_num    = sum(bool(re.search(r"\d", t)) for t in titles)
has_excl   = sum("！" in t or "!" in t for t in titles)
has_quest  = sum("？" in t or "?" in t for t in titles)
has_colon  = sum("：" in t or ":" in t for t in titles)
has_quote  = sum(bool(re.search(r"[「」“”\"]", t)) for t in titles)
lens = [len(t) for t in titles]
avg_len = sum(lens)/N

hook_hit  = sum(any(w in t for w in HOOK) for t in titles)
ent_hit   = sum(any(w in t for w in ENTITY) for t in titles)

hook_freq = Counter()
for t in titles:
    for w in HOOK:
        if w in t: hook_freq[w]+=1
ent_freq = Counter()
for t in titles:
    for w in ENTITY:
        if w in t: ent_freq[w]+=1

# 字符 n-gram 高频子串 (2~4 gram, 去掉纯标点/数字)
def good(s): return not re.search(r"[，。！？、：；…\s\d]", s)
gram = Counter()
for t in titles:
    for n in (2,3,4):
        for i in range(len(t)-n+1):
            s=t[i:i+n]
            if good(s): gram[s]+=1
# 过滤被更长串包含的冗余,保留有信息量的
top_gram = [(g,c) for g,c in gram.most_common(120) if c>=N*0.01]

print(f"## {name} — {N} 条标题 ({titles and ''})\n")
print(f"- 平均长度 **{avg_len:.1f}** 字 (区间 {min(lens)}~{max(lens)})")
print(f"- 含**数字** {pct(has_num)} | 含**感叹号** {pct(has_excl)} | 含**问号** {pct(has_quest)} | 含**冒号分段** {pct(has_colon)} | 含**引号** {pct(has_quote)}")
print(f"- 命中**情绪/时效钩子词** {pct(hook_hit)} | 命中**大厂/人物点名** {pct(ent_hit)}\n")
print(f"**高频钩子词 TOP20:** " + " · ".join(f"{w}({c})" for w,c in hook_freq.most_common(20)))
print()
print(f"**高频实体 TOP20:** " + " · ".join(f"{w}({c})" for w,c in ent_freq.most_common(20)))
print()
print(f"**高频字串 TOP40:** " + " · ".join(f"{g}({c})" for g,c in top_gram[:40]))
