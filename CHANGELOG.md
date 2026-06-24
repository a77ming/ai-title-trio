# Changelog

遵循 [语义化版本](https://semver.org/lang/zh-CN/) 的精神(标题风格框架,版本反映规则与资产的成熟度)。

## [Unreleased]
- 英文 README
- 更多 golden 场景 / 扩到第 4 家媒体

## [0.3] - 2026-06
### Added
- `scripts/check_golden.py` 升级为**事实边界评测器**:高危词(登顶/屠榜/网友…)需案例 `allow` 白名单授权
- 数据复现包:`scripts/fetch_qbitai.py`、`scripts/fetch_jiqizhixin_kuxai.py`、`fixtures/` 样本 + `STATS-SNAPSHOT.txt`
- `scripts/render_prompt.py`:没装 skill 也能把 prompt 喂任意 LLM
- GitHub Actions CI(`.github/workflows/check.yml`,含 render smoke test)
- issue / PR 模板、`.gitignore`
### Fixed
- 修 `examples/minimal.md` 与 README Hero 的"登顶/屠榜"事实越界
- 修 `STYLE-DATA.md` 失效文件引用;`DATA-PROVENANCE.md` 补完整复现步骤

## [0.2] - 2026-06
### Added
- 爆款 README(Hero Demo + Why star + 安装 + 数据表)
- `docs/DATA-PROVENANCE.md` 数据来源与方法,统一所有数据口径
- `scripts/analyze_titles.py` 统计脚本(可复核)
- `examples/golden/` 10 个标杆案例
- 三家 `references/*-style.md` 各加「❌ 禁用串味词」边界小节
- 社区扩展闭环:`docs/STYLE-ADAPTER.md`、`references/_template-style.md`、`CONTRIBUTING.md`、`docs/ROADMAP.md`
### Fixed
- 去掉 SKILL.md 写死的本机路径,可移植
- 修数据口径冲突(5739 抓取 / 5737 去重 / 机器之心 639)
- 重写 golden 中串味与事实越界的标题(屠榜/2折/网友:真香/国产核弹 等)

## [0.1] - 2026-06
### Added
- 初版 skill:量子位/机器之心/新智元 三家风格规则 + 主流程 SKILL.md
- 基于量子位 5737 条、机器之心 639 条真实标题蒸馏
