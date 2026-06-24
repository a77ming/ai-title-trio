# 自迭代日志 — ai-title-trio

**北极星**:做成能拿 1k★ 的开源 skill。同一个 AI 事件 → 一键输出量子位/机器之心/新智元三种顶流风格标题。护城河 = **真实语料蒸馏**(6378条),不是拍脑袋的 prompt 模板。

## 评分 Rubric(满分 100,codex/GPT-5 high 打分)
| 维度 | 分值 | 关注 |
|---|---|---|
| A. 风格规则准确&可操作 | 25 | 三家区分度;照着能起出对味的标题;有正反例 |
| B. 即时价值/哇时刻 | 20 | 对比示例是否震撼;3秒看懂卖点 |
| C. 开源完整度 | 20 | README/LICENSE/安装/示例/**可移植**(无写死路径) |
| D. 数据可信护城河 | 15 | 数据蒸馏的展示与说服力 |
| E. 易用性&触发设计 | 10 | skill 触发准;输出格式清晰好用 |
| F. 可扩展&社区友好 | 10 | 加新媒体容易;CONTRIBUTING |

## 轮次记录(我改进 → codex/GPT-5 high 在关键节点打分推动)
| 轮 | 主题 | codex总分 | 关键改动 |
|---|---|---|---|
| R1 | 开源骨架 + 基线评审 | **50** | 建repo/迁移/数据样本/git |
| R2 | 爆款 README + 可移植 | — | Hero Demo/Why star/MIT/去写死路径/统一口径 |
| R3 | 数据可信链 + 10 golden | **76** (+26) | DATA-PROVENANCE/统计脚本/10标杆案例 |
| R4 | 三家边界校准 | — | 加禁用串味词/重写golden去越界(屠榜/2折/网友真香) |
| R5 | 社区扩展闭环 | — | STYLE-ADAPTER/template/CONTRIBUTING/CHANGELOG/ROADMAP |
| R6 | 工程自证 | **88** (+12) | check_golden回归校验/minimal试跑/README数据自证 |
| R7 | 事实边界评测器 | — | check_golden加高危词白名单/修minimal越界 |
| R8 | 数据复现包 | — | 抓取脚本进repo/fixtures样本/统计快照 |
| R9 | 扩大受众 + CI | — | render_prompt(不装也能用)/GitHub Actions/demo |
| R10 | 发布打磨 + 终评 | **93** (+5) | 修首屏越界/版本0.3/.gitignore/issue·PR模板 |

## 分数曲线
**50 → 76 → 88 → 93**(满分100)。codex 终评:**"可以站上 1000 star 起跑线"**。

## 待用户拍板(发布前唯一外部依赖)
- README/CI 里的 GitHub `owner/repo` 占位,需替换成真实用户名后 push。
