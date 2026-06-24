#!/usr/bin/env python3
"""golden 回归校验 —— 自动抓「串味」和「风格不分离」。
检查 examples/golden/README.md 里三家标题:
  1. 每家标题不含自己的「禁用串味词」(防止新智元写成量子位等)
  2. 三家风格分离健康度:机器之心感叹号率应明显低于量子位
用法: python3 scripts/check_golden.py
退出码非0 = 有问题,可接入 CI / pre-commit。
"""
import re, sys, os

GOLDEN = os.path.join(os.path.dirname(__file__), "..", "examples", "golden", "README.md")

# 每家标题里「绝不该出现」的串味词(出现=串成别家或自造事实)
BANNED = {
    "量子位":   ["网友:真香", "网友：真香"],          # 量子位可情绪,但不自造舆论
    "机器之心": ["赛道再加注", "风口已至", "炸了", "真香", "遥遥领先", "杀疯", "干翻"],
    "新智元":   ["真香", "核弹", "网友:", "网友：", "刚上线就翻车", "大牛出走", "杀疯"],
}

def parse():
    """返回 [(媒体, 标题), ...],只取 '- emoji 媒体:' 开头的标题行。"""
    rows = []
    line_re = re.compile(r"^- (?:🔥|🎓|⚡)\s*(量子位|机器之心|新智元)[:：](.+)$")
    for ln in open(GOLDEN, encoding="utf-8"):
        m = line_re.match(ln.strip())
        if not m:
            continue
        media, rest = m.group(1), m.group(2)
        for t in re.findall(r"`([^`]+)`", rest):   # 反引号里的主推+备选
            rows.append((media, t.strip()))
    return rows

def main():
    rows = parse()
    if not rows:
        print("✗ 没解析到任何标题,检查 golden 格式"); return 1
    fails = []
    # 1. 禁用串味词
    for media, title in rows:
        for w in BANNED[media]:
            if w in title:
                fails.append(f"[串味] {media} 标题含禁用词「{w}」: {title}")
    # 2. 风格分离健康度:感叹号率
    rate = {}
    for media in ("量子位", "机器之心", "新智元"):
        ts = [t for m, t in rows if m == media]
        rate[media] = sum(("!" in t or "！" in t) for t in ts) / max(len(ts), 1)
    if not (rate["机器之心"] < rate["量子位"]):
        fails.append(f"[风格不分离] 机器之心感叹号率({rate['机器之心']:.0%}) 应明显低于量子位({rate['量子位']:.0%})")

    print(f"解析到 {len(rows)} 条标题 | 感叹号率 量子位{rate['量子位']:.0%} 机器之心{rate['机器之心']:.0%} 新智元{rate['新智元']:.0%}")
    if fails:
        print(f"\n✗ {len(fails)} 个问题:")
        for f in fails: print("  -", f)
        return 1
    print("✓ 全部通过:无串味,三家风格分离正常")
    return 0

if __name__ == "__main__":
    sys.exit(main())
