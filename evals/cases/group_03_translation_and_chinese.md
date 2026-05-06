---
scene: chinese_localization
recommended_level: medium
---

# Case 3.1 - 翻译腔常见词
original_text_1: |
  这意味着我们需要一个新的范式来解决问题。换句话说，现有方法已不适应当下。

expected_issues_1:
- 翻译腔("这意味着","换句话说")

ideal_output_guidance_1: |
  用更自然的中文表达替代，例如"那结果会怎样呢"、"也就是说"等，或直接用具体场景替换总结句。

# Case 3.2 - 中文标点与引号问题
original_text_2: |
  以下用例中:“用户体验明显提升”。——但数据不足。

expected_issues_2:
- 混合标点、引号使用不当

ideal_output_guidance_2: |
  建议用中文惯用的标点，避免英文引号/破折号；改写为更口语的表达并直接给出数据或删去断言。

# Case 3.3 - 中式礼貌与语气
original_text_3: |
  请注意，该方案或许适合某些团队，但也可能存在风险，敬请斟酌。

expected_issues_3:
- 过度礼貌导致模糊不清

ideal_output_guidance_3: |
  把礼貌语气转为简短建议+边界说明，例如"这个方案在小团队有效，但在大团队里可能需要额外的治理"。

# Positive 3.4 - 自然中文替代翻译腔
positive_text_1: |
  这套方法刚开始看着挺顺，真落到团队里，问题还是会卡在交接和责任边界上。

expected_score_positive_1: 1

ideal_positive_guidance_1: |
  用自然中文描述判断，不靠翻译腔连接词撑结构。

# Positive 3.5 - 中文化表达与边界说明
positive_text_2: |
  这个方案在五人以内的小团队里比较顺手，但人一多，信息同步和权限管理就得另补机制。

expected_score_positive_2: 2

ideal_positive_guidance_2: |
  句子自然，边界清楚，符合中文写作习惯。
