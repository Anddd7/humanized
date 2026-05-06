---
scene: structure_lists
recommended_level: medium
---

# Case 2.1 - 数字化步骤（教学风）
original_text_1: |
  接下来我将介绍这个工具的使用方法：第一步，下载；第二步，配置；第三步，运行。值得注意的是，这个工具意味着更高的效率。

expected_issues_1:
- 冒号与数字化结构（过度指令化，报告味）
- 套话("值得注意的是","意味着")

ideal_output_guidance_1: |
  如果目标是教程，保留数字步骤但改写为更口语化的短句；如为经验分享，改成一段叙事并把"意味着"替换为具体效果描述。

# Case 2.2 - 过度小标题与项目符号
original_text_2: |
  1. 问题背景
  2. 方法描述
  3. 结论

expected_issues_2:
- 结构过分规则化，缺乏故事感

ideal_output_guidance_2: |
  建议合并为流畅段落或用口语化转场把条目串起来；仅在方法论文章中有限度使用编号。

# Case 2.3 - 抽象总结句占比过高
original_text_3: |
  我们总结来看，团队协作效率得到了显著提升，整体流程更合理。

expected_issues_3:
- 抽象总结句，缺少场景和具体动作

ideal_output_guidance_3: |
  要求把抽象判断拆成具体动作或场景，提供一到两个落地的细节作为支撑。

# Positive 2.4 - 叙事替代列表
positive_text_1: |
  我们没再照着 PPT 一条条过，而是先把卡住交付的那一步拎出来。顺着这个点往回看，问题其实出在需求交接，而不是执行速度。

expected_score_positive_1: 2

ideal_positive_guidance_1: |
  用叙事和口语转场承接逻辑，替代僵硬的编号结构。

# Positive 2.5 - 可接受的轻结构
positive_text_2: |
  这事我只看三块：谁在等结果，谁在做决定，谁在反复返工。回到现场以后，真正拖慢节奏的其实是第三块。

expected_score_positive_2: 1

ideal_positive_guidance_2: |
  允许有限结构，但要像人在说话，不要写成教学提纲。
