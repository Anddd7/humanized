---
scene: claims_evidence
recommended_level: medium
---

# Case 5.1 - 绝对化断言
original_text_1: |
  这种方法可以解决所有问题，毫无疑问它是最优解。

expected_issues_1:
- 绝对化、缺少边界

ideal_output_guidance_1: |
  建议软化为带边界的判断，并请求或提供示例/数据支撑，如"在X场景下效果最好"。

# Case 5.2 - 数据引用但未说明来源
original_text_2: |
  我们在测试中观察到90%的成功率。这个数字说明该方案非常可靠。

expected_issues_2:
- 未交代数据来源，夸大结论

ideal_output_guidance_2: |
  要求交代测试规模、样本和时间窗口，或把结论改成"在我们的初步测试中"并提示需要验证。

# Case 5.3 - 空泛知识输出
original_text_3: |
  专家表示该技术会有广泛影响，很多研究支持这一点。

expected_issues_3:
- 引用模糊、缺少具体出处

ideal_output_guidance_3: |
  请将"专家"、"很多研究"替换为具体示例或标注为未经核实的概述。
