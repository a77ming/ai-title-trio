# 数据来源与方法（Data Provenance）

> 本项目的核心承诺是「风格规则来自真实语料蒸馏,不是拍脑袋」。本文公开每家的数据来源、口径、统计方法,供复核。

## 一、各家数据来源

### 量子位（QbitAI）
- **来源**:官网公开 WordPress REST API `https://www.qbitai.com/wp-json/wp/v2/posts`
- **字段**:`date` / `title` / `link`
- **抓取量**:5739 条;按 `link` 去重后 **5737 条**用于统计
- **时间范围**:2024-06-01 ~ 2026-06-24(近2年)
- **性质**:官网公开接口,无需登录,标题为公开信息

### 机器之心（Synced）
- **来源**:第三方收录站 AIHub(kuxai.com)的公开接口 `https://api.kuxai.com/api/v1/kol/articles?kolId=100`
- **字段**:`title` / `publish_time` / `stat_view`(阅读量) / `stat_approve` / `original_url`
- **抓取量**:**639 条**(AIHub 对该号的收录量)
- **时间范围**:2020-05-10 ~ 2024-02-03
- **亮点**:**带真实阅读量**,可按热度筛「真爆款」(见 `examples/jiqizhixin_top30_byviews.tsv`)
- **说明**:机器之心官网有反爬挡板,故采用第三方收录站数据;样本非全量,但足以蒸馏稳定的风格特征

### 新智元（AI Era）
- **来源**:**不重新抓取、不分发其语料**。风格规则直接复用社区 skill [`qiaomu-xinzhiyuan-title`](https://github.com/joeseesun/)(作者向阳乔木,基于其本地 2688 条新智元标题工作簿)
- **原因**:新智元主阵地在微信公众号,无易抓的全量官网;且尊重原作者已有的成果,避免重复造轮子
- **本项目所做**:在 `references/xinzhiyuan-style.md` 提供聚合场景下的精简兜底规则,并在 SKILL 中优先调用原 skill

## 二、统计方法

风格特征由 `scripts/analyze_titles.py` 计算,**纯规则、可复现**,不依赖分词库:
- **结构特征**:平均长度、含数字/感叹号/问号/冒号/引号的比例
- **关键词词典**:情绪/时效钩子词(刚刚、开源、最强…)、大厂/人物/机构实体命中率
- **字符 n-gram**:2~4 gram 高频子串(避开分词不准),提炼高频套路

复现:
```bash
python3 scripts/analyze_titles.py <titles.txt> <媒体名>
```

## 二之二、如何完整复现(从抓取到统计)

```bash
# 1. 重新抓取(可选,得到全量语料)
python3 scripts/fetch_qbitai.py            # 量子位 → qbitai_titles.txt
python3 scripts/fetch_jiqizhixin_kuxai.py 100 jiqizhixin   # 机器之心 → kuxai_jiqizhixin.txt

# 2. 用仓库自带的小样本复核统计口径(无需联网)
python3 scripts/analyze_titles.py fixtures/qbitai_sample.txt 量子位样本
python3 scripts/analyze_titles.py fixtures/jiqizhixin_sample.txt 机器之心样本
#   → 样本上的占比应与 fixtures/STATS-SNAPSHOT.txt 一致,
#     且与全量结论同向(量子位感叹号 ~33% ≫ 机器之心 ~3%),证明风格差异不是抽样偶然。
```

`fixtures/` 只放少量演示样本(不分发全量原文);`STATS-SNAPSHOT.txt` 是样本统计快照,供离线复核。抓取脚本生成的全量文件(`*_titles.*`、`kuxai_*.*`)已被 `.gitignore` 忽略,复现者运行后不会误把全量原文提交进仓库。

## 三、口径一致性对照

| 数字 | 含义 |
|---|---|
| 量子位 5739 | 官网 API 原始抓取量 |
| 量子位 5737 | 去重后用于统计的条数(README/STYLE-DATA 用此口径) |
| 机器之心 639 | AIHub 收录量(即统计样本量) |
| 新智元 2688 | 上游 qiaomu skill 工作簿规模(非本项目抓取) |

## 四、版权与边界
- 所有标题均为各媒体**已公开发布**的信息。
- 本项目**仅做聚合统计与风格分析**,不分发任何一家的全量标题原文;`examples/` 下仅含少量用于演示的样本。
- 若任何来源方希望移除其样本,请提 issue,我们会及时处理。
- 生成的标题遵循 Hard Rules:**不捏造事实**,不替用户编造未提供的数字/机构/人名。
