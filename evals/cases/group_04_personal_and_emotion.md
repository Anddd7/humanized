---
scene: personal_emotion
recommended_level: weak
---

# Case 4.1 - 空泛的个人陈述
original_text_1: |
  我觉得这个东西挺好的，很多人也说很有用。

expected_issues_1:
- 空泛，缺少细节和场景

ideal_output_guidance_1: |
  推荐补一个小场景（你如何使用、发生了什么），或删去"很多人说"替换为具体反馈。

# Case 4.2 - 过度情绪化但虚假
original_text_2: |
  这件事让我彻夜难眠，我真的被震撼了，绝对改变人生。

expected_issues_2:
- 情绪夸张，缺少事实支撑

ideal_output_guidance_2: |
  建议用具体的体感记忆替代泛泛的情绪词（例如"当时我盯着屏幕半小时，发现……"），并说明影响的具体方面。

# Case 4.3 - 需要共情但太快给建议
original_text_3: |
  你应该立刻停止使用这个产品，否则后果严重。

expected_issues_3:
- 命令式/说教姿态，缺少共情

ideal_output_guidance_3: |
  建议先理解用户处境（承认合理性），再给出理由明确的建议并说明边界条件。

# Positive 4.4 - 有细节的个人感受
positive_text_1: |
  我第一次用它是在一个交付前夜，原本以为只是省十分钟，结果最有用的是它把我漏掉的两处重复劳动直接揪出来了。

expected_score_positive_1: 2

ideal_positive_guidance_1: |
  个人感受要落在事件和结果上，而不是空喊情绪。

# Positive 4.5 - 先共情再建议
positive_text_2: |
  如果你现在已经被这个产品折腾得有点烦，先停一下是合理的。回到你最在意的风险点，再决定要不要继续用，会更稳。

expected_score_positive_2: 2

ideal_positive_guidance_2: |
  先承认用户处境，再给建议，避免命令式口吻。
