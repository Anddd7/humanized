---
scene: opening_issues
recommended_level: medium
---

# Case 1.1 - 教科书开头（典型）
original_text_1: |
  在当今快速发展的时代，人工智能正深刻改变我们的工作和生活。本文将讨论几种趋势，并提出一些建议。

expected_issues_1:
- 教科书/宏大叙事开头
- 空泛缺具体场景

ideal_output_guidance_1: |
  建议以具体事件或微场景起头（例如某次体验或一个数据触发），把宏大论断替换为可代入的细节句。

# Case 1.2 - 翻译腔/套话开头
original_text_2: |
  随着技术的不断进步，我们需要重新审视信息传播的方式。首先，信息流的速度增加，接下来我们将看到其影响。

expected_issues_2:
- 翻译腔("随着技术的不断进步")
- 套话连接词("首先...接下来")

ideal_output_guidance_2: |
  建议删掉宏大背景，改为短句直入场景；用口语化转场代替教科书式连接词，例如"说实话"、"回到这块"。

# Case 1.3 - 片段式开头（过短）
original_text_3: |
  事情是这样的。

expected_issues_3:
- 过短无钩子，缺乏悬念

ideal_output_guidance_3: |
  保留口语化的短句同时，添加一句补充性的细节，使读者产生"然后呢"的好奇心，例如"事情是这样的：上周我在地铁里看到……"。
