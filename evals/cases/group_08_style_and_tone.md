---
scene: style_tone
recommended_level: medium
---

# Case 8.1 - 过度口语化（低质量）
original_text_1: |
  这玩意太骚了，我直接服了，尼玛，卧槽，太牛逼了。

expected_issues_1:
- 粗口与口癖过多，可能冒犯读者或显得不专业

ideal_output_guidance_1: |
  默认克制粗口，建议用轻度吐槽或委婉表达；如果目标读者接受强口语再保留，但需用户确认。

# Case 8.2 - 语气过于冷静（AI味）
original_text_2: |
  经测试，系统表现符合预期，性能指标见表。

expected_issues_2:
- 汇报式太冷，缺少作者视角和体验

ideal_output_guidance_2: |
  建议补作者个人视角或一句短的结论性评价，以增加温度感。

# Case 8.3 - 反复强调造成呆板
original_text_3: |
  我认为，这个问题有三个方面值得关注。第一，...第二，...第三，...

expected_issues_3:
- 重复模板化句式，缺少节奏波动

ideal_output_guidance_3: |
  建议把部分条目以生动场景或短句断裂处理，形成节奏感。

# Positive 8.4 - 有温度但不过火
positive_text_1: |
  这东西第一次用的时候确实让我眼前一亮，但冷静下来再看，它最值钱的还是替我省掉了那些机械重复的步骤。

expected_score_positive_1: 2

ideal_positive_guidance_1: |
  有情绪起伏，但不靠粗口堆效果。

# Positive 8.5 - 冷静里带作者视角
positive_text_2: |
  测下来它的性能基本达标，不过真正让我愿意继续用的，不是数字本身，而是它没有在关键步骤上拖后腿。

expected_score_positive_2: 2

ideal_positive_guidance_2: |
  允许理性语气，但最好加一层作者判断，减少 AI 汇报感。
