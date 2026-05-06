---
scene: tools_names
recommended_level: medium
---

# Case 7.1 - 空泛工具名
original_text_1: |
  我们用了一个AI工具来做数据清洗，结果非常好。

expected_issues_1:
- 空泛工具名（"一个AI工具"）

ideal_output_guidance_1: |
  建议写出具体工具名或描述工具的关键特性；如果不便透露，说明类型与核心行为模式。

# Case 7.2 - 过度品牌引用或吹捧
original_text_2: |
  X 产品非常牛逼，绝对是行业第一。

expected_issues_2:
- 宣传式语气，夸大

ideal_output_guidance_2: |
  要求列出可信的对比基准或把语气改成个人体验感受并提供边界。

# Case 7.3 - 模糊替代词滥用
original_text_3: |
  该模型表现一般，但有潜力。

expected_issues_3:
- 模糊评价，无具体衡量指标

ideal_output_guidance_3: |
  建议补充具体度量或样例说明"表现一般"的具体现象。

# Positive 7.4 - 具体工具与行为
positive_text_1: |
  我们用的是 OpenRefine 做第一轮清洗，最省事的不是“自动化”三个字，而是它能把重复格式一次性归并掉。

expected_score_positive_1: 2

ideal_positive_guidance_1: |
  写出具体工具和关键行为，比泛称“AI 工具”更可信。

# Positive 7.5 - 克制评价
positive_text_2: |
  这个模型在摘要任务上还行，至少对 500 字以内的纪要，它能先帮我压掉明显重复句，但长文结构还是会飘。

expected_score_positive_2: 2

ideal_positive_guidance_2: |
  评价要落在任务和表现上，不要空喊“很强”或“有潜力”。
