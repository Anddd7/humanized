# humanized

`humanized` 是一个手动调用的中文内容终审 skill。

它的职责不是代替作者起草内容，而是对已经存在的文本做最终 review，重点处理这些问题：

- AI 味
- 模板味
- 汇报味
- 说教味
- 翻译腔
- 空泛感

它适合放在写作链路的最后一层，做发布前的风格校正、活人感增强和最小改写建议。

## 定位

- 这是一个 `review skill`，不是 `draft skill`
- 默认目标是最小修改，不是整篇重写
- 风格优化必须服从准确性，不能为了“更像人”而修改事实
- 主文件负责预检和路由，具体规则下沉到 `references/`

如果用户真正要的是起草、扩写、续写、按风格出稿，应该切换到对应写作 skill，而不是继续使用 `humanized`。

## 目录结构

```text
humanized/
├── SKILL.md
├── README.md
├── references/
│   ├── scenes.md
│   ├── style-rules.md
│   ├── emotion-rules.md
│   ├── colloquial-rules.md
│   ├── chinese-habits.md
│   └── examples.md
└── evals/
    ├── rubric.md
    ├── checker.py
    └── cases/
```

## 文件职责

### `SKILL.md`

主入口文件，只负责这些事情：

- 定义 skill 的边界
- 定义输入、输出和档位
- 做预检
- 把问题路由到对应 reference 文件
- 规定四层审查框架

它不应该继续膨胀成一个几百行的“总规则大杂烩”。

### `references/scenes.md`

负责问题场景识别和路由。

适合放：

- 场景标签
- 场景症状
- 场景优先级
- 文章类型专项检查

### `references/style-rules.md`

负责总体风格内核。

适合放：

- 开头规则
- 结构去模板化
- 节奏
- 反模板改写
- 泛化词和空泛表达治理

### `references/emotion-rules.md`

负责作者位置、情绪、姿态和同理心。

适合放：

- 情绪触发点
- 作者位置
- 平视姿态
- 对立面理解
- 反说教规则

### `references/colloquial-rules.md`

负责口语化和聊天感。

适合放：

- 转场
- 句式断裂
- 节奏呼吸
- 口语强度控制

### `references/chinese-habits.md`

负责中文语感、本土表达和翻译腔治理。

适合放：

- 中文自然句法
- 翻译腔替换
- 中文关系感
- 标点和语气习惯

### `references/examples.md`

负责正反例和改写对照。

适合放：

- 开头对照
- 转场对照
- 情绪对照
- 方法论对照
- 抽象句到场景句的改写示例

## 预检路由

`humanized` 的核心不是“套规则”，而是先判断问题属于哪一类，再去对应规则文件里拿约束。

### 1. 任务类型预检

- `review`，继续用本 skill
- `rewrite`，先确认是否仍以最小保留原文为前提
- `draft`，停止本 skill，切回写作 skill

### 2. 强度预检

- `弱`，只处理语言和节奏问题
- `中`，处理语言、结构、内容支撑
- `强`，增加最终活人感终审

### 3. 文本形态预检

- `short_fragment`
- `article_section`
- `full_article`
- `chat_copy`

短文本优先看风格、口语、中文习惯，长文本再拉高结构和内容质量要求。

### 4. 场景预检

主场景标签包括：

- `opening_issues`
- `structure_lists`
- `chinese_localization`
- `personal_emotion`
- `claims_evidence`
- `methods_actionable`
- `tools_names`
- `style_tone`
- `source_examples`
- `edge_shortforms`

### 5. Reference 路由

默认总是查：

- `references/style-rules.md`

再按问题补充：

- 情绪和姿态问题 -> `references/emotion-rules.md`
- 口语和节奏问题 -> `references/colloquial-rules.md`
- 中文和翻译腔问题 -> `references/chinese-habits.md`
- 场景专项 -> `references/scenes.md`
- 需要正反例校准 -> `references/examples.md`

推荐做法：

- 1 个主场景
- 1 到 2 个次场景
- 最多 3 个主规则文件 + 1 个示例文件

不要每次把全部 references 机械叠加。

## 输出档位

### 弱

- 输出 3 到 7 条最小修改建议
- 不强行输出完整长报告
- 适合片段、短文案、评论、口播稿

### 中

- 输出 L1-L3 结构化报告
- 给出修复优先级
- 给出最小改法

### 强

- 输出 L1-L4 完整终审报告
- 明确 `Pass / Needs Fix`
- 适合发布前最终检查

## 维护原则

### 1. 主文件保持轻量

新增规则时，优先判断应不应该进入 `references/`，而不是继续往 `SKILL.md` 里堆。

### 2. 每个 reference 文件结构固定

默认保持四段：

- 核心原则
- 坏味道
- 最佳实践
- 最终校验

这样后续新增规则时，结构不会散。

### 3. 新规则要归类，不要游离

新增一条规则前，先判断它属于：

- 场景
- 风格
- 情绪
- 口语化
- 中文习惯
- 范例

如果一条规则跨多个文件，优先放主归属文件，其他地方只保留路由或简短引用。

### 4. 示例和规则分开维护

- 判断标准放规则文件
- 正反例放 `examples.md`

不要把大量例子重新塞回主规则文件里。

### 5. 准确性红线不动

无论怎么扩写、润色、去 AI 化，都不能：

- 编造经历
- 编造数据
- 擅改时间
- 擅改引用
- 用更极端的表达替代更准确的表达

## 和 `evals` 的关系

`evals/` 用来评估这个 skill 的输出质量。

目前场景命名已经和主 skill 基本对齐，例如：

- `opening_issues`
- `structure_lists`
- `chinese_localization`
- `personal_emotion`
- `claims_evidence`
- `methods_actionable`
- `tools_names`
- `style_tone`
- `source_examples`
- `edge_shortforms`

如果后面新增场景标签，最好同步更新：

- `references/scenes.md`
- `evals/cases/*.md`
- `evals/rubric.md`

## 推荐维护流程

1. 先判断新需求属于哪个维度
2. 修改对应 `references/*.md`
3. 只有在入口逻辑变化时才修改 `SKILL.md`
4. 如果是新场景，补 `evals/cases`
5. 检查是否出现重复规则或失效引用

## 当前状态

当前版本已经完成这些重构：

- 主文件从单体大文档改成预检路由入口
- 规则拆分到多个 reference 文件
- 清理了失效引用路径
- 把场景、风格、情绪、口语化、中文习惯、范例分层维护

后续如果要继续演进，优先方向通常有两个：

1. 补 `evals`，让每个 scene 都有更完整的 case coverage
2. 补 `examples.md`，增加更多“原句 -> 更好改法 -> 判断点”对照
