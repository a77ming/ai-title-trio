<div align="center">

# 🎯 AI 三大顶流标题 · Title Trio

**同一条 AI 新闻,一键生成「量子位 / 机器之心 / 新智元」三种顶流风格的标题。**

*One AI story → three top-tier Chinese tech-media headline styles, in one shot.*

风格规则不是拍脑袋,而是从 **6300+ 条真实历史标题**里统计蒸馏出来的。

</div>

---

## ✨ 3 秒看懂(Hero Demo)

> **输入素材**:阿里通义千问团队开源 Qwen3-Coder,3B 参数,代码生成基准超过 GPT-5,可本地运行。

| | 主推标题 | 风格信号 |
|---|---|---|
| 🔥 **量子位** | 刚刚,阿里又开源了!3B小模型写代码,直接干翻GPT-5 | 「刚刚」时效 + 感叹号 + 「干翻」情绪 + 蹭GPT-5 |
| 🎓 **机器之心** | 阿里通义千问团队开源Qwen3-Coder:3B参数,代码生成基准超越GPT-5,可本地运行 | 团队+方法名 + 陈述无感叹 + 「基准/可本地运行」硬信息 |
| ⚡ **新智元** | 3B反超GPT-5!阿里开源Qwen3-Coder,代码能力拉满还能本地跑 | 数字打头 + 强转折「反超」 + 实体密度高(素材只说"超过",不写"登顶") |

同一个事实,**量子位炸、机器之心稳、新智元冲**——区分度肉眼可见。这就是这个 skill 的价值。

## ⭐ 为什么值得 star

- **真实语料蒸馏**:量子位 5737 条 + 机器之心 639 条历史标题统计分析,不是空想的 prompt 模板。统计口径与方法全部[公开可复核](docs/DATA-PROVENANCE.md)。
- **三家风格真有区分度**:感叹号占比 量子位 37% vs 机器之心 4%;问号 5.6% vs 17%——数据说话,见[风格数据](docs/STYLE-DATA.md)。
- **不捏造事实**:三家共用 Hard Rules,干素材自动降级到克制版,绝不替你编「全球首个/Nature/具体金额」。
- **可扩展成框架**:不止三家,欢迎 PR 新增「晚点 / APPSO / 36氪AI / InfoQ」等风格,见[扩展协议](docs/STYLE-ADAPTER.md)。

## 📈 风格分离度(数据自证,不是嘴上说)

跑 `python3 scripts/check_golden.py`,对标杆案例里三家标题做体检,**感叹号使用率**:

| | 🔥 量子位 | 🎓 机器之心 | ⚡ 新智元 |
|---|---|---|---|
| 感叹号率 | **88%** | **0%** | 25% |

量子位逢标题必炸、机器之心一个感叹号都不用、新智元居中——**三家风格被数字钉死,不会串味**。这个脚本也是回归测试:任何改动只要让三家串味或风格趋同,CI 就会红。

## 🚀 安装

**Claude Code:**
```bash
# 方式一:克隆到 skills 目录
git clone https://github.com/a77ming/ai-title-trio ~/.claude/skills/ai-title-trio
# 方式二:用 skills 包管理器
npx skills add a77ming/ai-title-trio
```

**Codex / 其他 agent:** 把本仓库作为目录,让 agent 读 `SKILL.md` 即可。

## 💬 怎么用

装好后,直接对你的 agent 说:

> 「用三大号风格给我起『DeepSeek-V4 发布,数学推理超过 o5』的标题」

或贴一篇文章/一个原标题,它会自动输出三家 ×(主推 + 备选)。只想要一家时也能单出。

- 👉 **一分钟试跑**:[`examples/minimal.md`](examples/minimal.md)(复制一行即可看到期望输出)
- 📚 **10 个标杆案例**:[`examples/golden/`](examples/golden/)(论文开源、大厂发布、融资、翻车、低信息、敏感题材……)
- 🧩 **没装 skill 也能用**:`python3 scripts/render_prompt.py "你的素材"`,把输出的 prompt 复制到任意 LLM(ChatGPT/Claude/…)即可得到三家标题。

## 📊 数据与方法

| 媒体 | 样本量 | 时间范围 | 来源 | 阅读量 |
|---|---|---|---|---|
| 量子位 | 5737 条 | 2024-06 ~ 2026-06 | 官网公开 API | — |
| 机器之心 | 639 条 | 2020-05 ~ 2024-02 | AIHub 收录 | ✅ 带阅读量 |
| 新智元 | 风格规则 | — | 复用 [`qiaomu-xinzhiyuan-title`](https://github.com/joeseesun/) | — |

完整抓取方式、字段、口径见 [DATA-PROVENANCE.md](docs/DATA-PROVENANCE.md)。

## 🧩 扩展新媒体风格

想加一家新媒体?按 [STYLE-ADAPTER.md](docs/STYLE-ADAPTER.md) 提供「人设一句话 + 量化特征 + 5个模板 + 正反例 + 自检清单 + ≥30条样本」,提 PR 即可。目标是把它从「三家标题」做成「**中文科技媒体标题风格蒸馏框架**」。

## 📄 License

[MIT](LICENSE) · 标题语料均为公开信息,本项目仅做聚合统计分析。
