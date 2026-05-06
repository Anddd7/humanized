---
scene: source_examples
recommended_level: medium
---

# Case 9.1 - 个人化尾部或署名引用（来自 khazix 风格）
original_text_1: |
  以上，既然看到这里了，如果觉得不错，随手点个赞、在看、转发三连吧，如果想第一时间收到推送，也可以给我个星标⭐～

expected_issues_1:
- 过度绑定作者身份，不适用于通用审稿

ideal_output_guidance_1: |
  作为审稿器，建议标注这是作者个人尾部语气，不强制保留；建议提供保守版和保留版两种改写建议。

# Case 9.2 - 特定工具/事件引用（OpenClaw样例）
original_text_2: |
  我把OpenClaw装在了我的旧笔记本上，然后发现很多权限配置要手动改。

expected_issues_2:
- 如果为通用审稿，应保留具体场景，但不要代写或扩大事实

ideal_output_guidance_2: |
  标注事实是否基于作者自述；如果作者未提供细节，建议询问更多信息而非编造。

# Case 9.3 - 风格借鉴风险
original_text_3: |
  卡兹克的风格总是带着一点玩笑和粗口，他常常写到"愚钝如我"。

expected_issues_3:
- 直接引用他人风格可能引发版权/风格绑定问题

ideal_output_guidance_3: |
  作为审稿器应把风格引用转为通用建议（比如"可以更口语化一点"），并提醒用户是否需要保持原风格特征。
