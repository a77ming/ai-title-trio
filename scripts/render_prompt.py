#!/usr/bin/env python3
"""把一段素材渲染成可直接粘给任意 LLM 的「三家标题」prompt。
无需安装 skill —— 复制输出到 ChatGPT / Claude / 任意对话框,即可得到三家标题。
用法:
  python3 scripts/render_prompt.py "OpenAI发布GPT-5.5,数学AIME 96分,降价40%"
  echo "素材" | python3 scripts/render_prompt.py
"""
import sys

material = " ".join(sys.argv[1:]).strip() or sys.stdin.read().strip()
if not material:
    print("用法: python3 scripts/render_prompt.py \"你的素材\"", file=sys.stderr); sys.exit(1)

PROMPT = f"""你是中文 AI 科技媒体标题专家。把下面这条素材,改写成「量子位 / 机器之心 / 新智元」三种风格的标题,各给主推+1备选。

三家风格必须区分开:
🔥 量子位 = 喊情绪:刚刚/感叹号/蹭大厂名人,约31字。禁:自造网友反应、编素材没有的数字。
🎓 机器之心 = 陈述事实:团队提出/方法名/登刊/代码已开源,几乎不用感叹号,约35字。禁:产业话术(如"赛道再加注")、情绪梗。
⚡ 新智元 = 压信息:实体堆叠(大厂+名人+顶刊)+数字钩子+强转折,24-42字。禁:网络梗(真香/核弹)、量子位式开场。
   关键:新智元 ≠ 量子位+数字,杀伤力来自实体密度,不是情绪音量。

铁律(三家通用):不捏造事实。不编素材里没有的「登顶/屠榜/全球第一/Nature/具体金额/网友反应」。干素材就老实克制写。敏感题材(医疗/金融/法律/安全)保留限定语。保留真实英文名(GPT-5/Claude/DeepSeek 等)。

输出格式:
🔥 量子位:<主推> / <备选>
🎓 机器之心:<主推> / <备选>
⚡ 新智元:<主推> / <备选>
事实边界:<若某些词需素材佐证,在此标注>

素材:{material}"""

print(PROMPT)
