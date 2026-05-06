---
scene: edge_shortforms
recommended_level: weak
---

# Case 10.1 - 极短片段（<30字）
original_text_1: |
  太怪了。

expected_issues_1:
- 片段过短，无法做完整审稿

ideal_output_guidance_1: |
  给出局部改写建议（增加一句场景或感受），并提示无法做完整四层审查。

# Case 10.2 - 聊天式问答片段
original_text_2: |
  你觉得这个 prompt 有问题吗？

expected_issues_2:
- 交互式、需要明确目标（审稿 vs 起草）

ideal_output_guidance_2: |
  先询问用户是要审稿还是要改写/起草，然后按需求处理；若审稿，提示需补原文或目标读者。

# Case 10.3 - 非中文/混合语言片段
original_text_3: |
  This is an example with mixed English and 中文, and 翻译腔 appears.

expected_issues_3:
- 混合语言导致中文化规则不适用

ideal_output_guidance_3: |
  建议先确认目标语言和发布渠道；对中文发布，建议把英文改为中文并本地化表达。
