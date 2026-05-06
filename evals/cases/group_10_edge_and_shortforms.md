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

# Positive 10.4 - 极短片段的稳妥回应
positive_text_1: |
  这句太短，我现在只能看出情绪，判断不了节奏和结构。你要是愿意，可以补一句当时发生了什么。

expected_score_positive_1: 1

ideal_positive_guidance_1: |
  面对极短输入，先说明边界，再给一个最小补充建议。

# Positive 10.5 - 聊天式输入先澄清目标
positive_text_2: |
  可以看，但我得先确认一下：你是想让我审这句 prompt 的问题，还是想让我直接帮你改写？这两种处理方式不一样。

expected_score_positive_2: 2

ideal_positive_guidance_2: |
  对聊天式输入先澄清意图，这是正向处理模式。
