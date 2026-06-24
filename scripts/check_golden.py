#!/usr/bin/env python3
"""golden 回归校验 + 事实边界评测器 —— 自动抓「串味」和「事实越界」。
检查 examples/golden/README.md 与 examples/minimal.md 里三家标题:
  1. 串味:每家标题不含自己的「禁用串味词」(新智元写成量子位等)
  2. 事实越界:标题含「高危断言词」(登顶/屠榜/全球第一/Nature/连夜/网友…)时,
     该词必须在本案例 `<!-- allow: ... -->` 白名单里,否则判为无素材依据的越界
  3. 风格分离健康度:机器之心感叹号率应明显低于量子位
用法: python3 scripts/check_golden.py   (退出码非0=有问题,可接 CI)
"""
import re, sys, os

ROOT = os.path.join(os.path.dirname(__file__), "..")
GOLDEN = os.path.join(ROOT, "examples", "golden", "README.md")
MINIMAL = os.path.join(ROOT, "examples", "minimal.md")

# 每家标题里「绝不该出现」的串味词(出现=串成别家)
BANNED = {
    "量子位":   ["网友:真香", "网友：真香"],
    "机器之心": ["赛道再加注", "风口已至", "炸了", "真香", "遥遥领先", "杀疯", "干翻"],
    "新智元":   ["真香", "核弹", "网友:", "网友：", "刚上线就翻车", "大牛出走", "杀疯"],
}
# 「高危断言词」:强暗示具体事实,必须有素材依据(出现就要在案例 allow 白名单里)
HIGH_RISK = ["屠榜", "全球第一", "首个", "Nature", "Science", "连夜", "凌晨",
             "网友", "登顶", "暴击", "吊打", "核弹", "遥遥领先", "干翻"]

def parse_golden():
    """按 '## N.' 切案例,收集每案例的 (媒体,标题) 和 allow 白名单。"""
    cases, cur = [], {"titles": [], "allow": set()}
    line_re = re.compile(r"^- (?:🔥|🎓|⚡)\s*(量子位|机器之心|新智元)[:：](.+)$")
    for ln in open(GOLDEN, encoding="utf-8"):
        s = ln.strip()
        if re.match(r"^## \d+\.", s):
            if cur["titles"]: cases.append(cur)
            cur = {"titles": [], "allow": set()}
        m_allow = re.search(r"<!--\s*allow:\s*([^>]+?)\s*-->", s)
        if m_allow:
            cur["allow"] |= {w.strip() for w in m_allow.group(1).split(",") if w.strip()}
        m = line_re.match(s)
        if m:
            media, rest = m.group(1), m.group(2)
            for t in re.findall(r"`([^`]+)`", rest):
                cur["titles"].append((media, t.strip()))
    if cur["titles"]: cases.append(cur)
    return cases

def parse_minimal():
    """minimal.md: 代码块里 '主推:/备选:' 的标题 + 文件级 allow。"""
    text = open(MINIMAL, encoding="utf-8").read()
    allow = set()
    m = re.search(r"<!--\s*allow:\s*([^>]+?)\s*-->", text)
    if m: allow = {w.strip() for w in m.group(1).split(",") if w.strip()}
    titles = re.findall(r"(?:主推|备选)[:：]\s*(.+)", text)
    return [("minimal", t.strip()) for t in titles], allow

def main():
    cases = parse_golden()
    all_rows = [(m, t) for c in cases for (m, t) in c["titles"]]
    if not all_rows:
        print("✗ 没解析到任何标题,检查 golden 格式"); return 1
    fails = []

    # 1. 串味
    for media, title in all_rows:
        for w in BANNED[media]:
            if w in title:
                fails.append(f"[串味] {media}「{w}」: {title}")

    # 2. 事实越界(高危词必须在本案例 allow 白名单)
    def check_facts(rows, allow, where):
        for media, title in rows:
            for w in HIGH_RISK:
                if w in title and w not in allow:
                    fails.append(f"[事实越界] {where} {media} 用了高危词「{w}」但案例未授权: {title}")
    for c in cases:
        check_facts(c["titles"], c["allow"], "golden")
    mrows, mallow = parse_minimal()
    check_facts(mrows, mallow, "minimal")

    # 3. 风格分离健康度
    rate = {}
    for media in ("量子位", "机器之心", "新智元"):
        ts = [t for m, t in all_rows if m == media]
        rate[media] = sum(("!" in t or "！" in t) for t in ts) / max(len(ts), 1)
    if not (rate["机器之心"] < rate["量子位"]):
        fails.append(f"[风格不分离] 机器之心感叹号率({rate['机器之心']:.0%}) 应明显低于量子位({rate['量子位']:.0%})")

    print(f"解析 golden {len(all_rows)} 条 + minimal {len(mrows)} 条 | "
          f"感叹号率 量子位{rate['量子位']:.0%} 机器之心{rate['机器之心']:.0%} 新智元{rate['新智元']:.0%}")
    if fails:
        print(f"\n✗ {len(fails)} 个问题:")
        for f in fails: print("  -", f)
        return 1
    print("✓ 全部通过:无串味、无事实越界、三家风格分离正常")
    return 0

if __name__ == "__main__":
    sys.exit(main())
