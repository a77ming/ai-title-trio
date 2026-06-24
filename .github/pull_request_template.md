## 这个 PR 做了什么


## 如果新增/修改了媒体风格,请确认(见 docs/STYLE-ADAPTER.md)
- [ ] 样本真实、来源可说明、≥30 条
- [ ] 量化特征是 `scripts/analyze_titles.py` 跑出来的,不是手写
- [ ] `references/<媒体>-style.md` 有「❌ 禁用串味词」小节
- [ ] 至少 2 个 golden 案例,含「为什么不像另一家」
- [ ] `docs/DATA-PROVENANCE.md` 已登记来源
- [ ] 本地 `python3 scripts/check_golden.py` 通过

## 通用
- [ ] 没有引入会捏造事实的表述;敏感题材保留限定语
- [ ] 没提交任何媒体的全量标题原文
