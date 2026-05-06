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
