# 工程方法对照

本页供维护者复核来源，日常任务不加载。参考 Matt Pocock 的 [AI Hero 技能目录](https://www.aihero.dev/skills)和 [GitHub 项目说明](https://github.com/mattpocock/skills)。左栏沿用公开名称以便查找，中栏是本包独立实现的主要入口。该表说明取舍，不代表原项目的命令、自动化或兼容性。

| 参考名称 | 本包入口 | 取舍依据 |
| --- | --- | --- |
| `setup-matt-pocock-skills` | [拟定能力与角色配置](../skills/collaboration/setup-pstack/SKILL.md) | 已有能力配置覆盖环境盘点，保留本地模板，不接入第三方安装器。 |
| `ask-matt` | [选择入口](../skills/navigation/poteto-help/SKILL.md) | 复用入口选择。已有直接路径时无需额外咨询。 |
| `grill-with-docs` | [审视假设](../skills/requirements/interrogate/SKILL.md) | 补充取舍记录条件，优先沿用项目约定，无许可只给草案。 |
| `to-spec` | [澄清验收标准](../skills/requirements/sharpen/SKILL.md) | 把目标写为可追溯编号、正反例与非目标，区分约定和假设。 |
| `to-tickets` | [多阶段计划](../workflows/phases.md) | 把规格拆成可单独演示的行为，列直接前置和失败判据，不自动提交工单。 |
| `implement` | [功能开发](../workflows/feature.md) | 以一项规格贯通输入到结果，保留改动和实际验收的对应关系。 |
| `code-review` | [并行待审](../workflows/parallel-review.md) | 分别判断规格与实现质量。顺序完成即可，证据不足时不互相代替。 |
| `retro` | [复盘过程](../skills/collaboration/reflect/SKILL.md) | 只选一项值得改进的偏差，记录复测与撤回条件。 |
| `wayfinder` | [多阶段计划](../workflows/phases.md) | 在任务拆分之前区分决策依赖、已知信息和可独立推进的工作。 |
| `prototype` | [原型](../workflows/prototype.md) | 保留围绕单个假设的虚构演示，不引入自动建项目或清理。 |
| `research` | [调查](../workflows/investigate.md) | 先核对已有材料的出处与版本，明示证据冲突，保持默认离线。 |
| `improve-codebase-architecture` | [重构](../workflows/refactor.md) | 按调用方负担和实际变化选重构点，评估简化收益与迁移成本。 |
| `diagnosing-bugs` | [缺陷修复](../workflows/fix.md) | 已有复现和根因验证，收紧为一次验证一个可观察行为。 |
| `triage` | [调查](../workflows/investigate.md) | 按影响和复现线索归组，保留症状相近但根因不同的可能。 |
| `wizard` | [提炼可重复流程](../skills/engineering/automate-me/SKILL.md) | 复用分步预演、暂停和恢复说明，省略自动写脚本与启动外部程序。 |
| `implement-spec` | [功能开发](../workflows/feature.md) | 复用逐条实现和验收。整份规格也按依赖推进，不假设并行能力。 |
| `grill-me` | [审视假设](../skills/requirements/interrogate/SKILL.md) | 复用关键问题筛选，先查证据，减少无效追问。 |
| `handoff` | [接手文字上下文](../skills/understanding/ketchup/SKILL.md) | 已有检查点、未决条件和下一步，交接不继承旧授权。 |
| `to-questionnaire` | [审视假设](../skills/requirements/interrogate/SKILL.md) | 待他人回答的关键问题附答复人和阻塞范围，无须新建问卷工具。 |
| `teach` | [用实例讲解](../skills/communication/teach/SKILL.md) | 保留小样例、练习与核对，不假设有跨会话记忆。 |
| `wait-what` | [复述需求](../skills/requirements/in-your-own-words/SKILL.md) | 沿用简明转述。普通解释直接回答。 |
| `writing-for-agents` | [技能编写](../workflows/skill-author.md) | 复用触发、反例、边界和缺能力场景，保持单页可用。 |
| `pr` | [PR创建](../workflows/pr-draft.md) | 复用动机、变化、证据和回退草稿，不触发远端创建。 |
| `codebase-design` | [设计模块边界](../skills/design/architect/SKILL.md) | 比较接口承担的工作与调用方需要了解的细节，识别纯转发。 |
| `domain-modeling` | [审视假设](../skills/requirements/interrogate/SKILL.md) | 给领域词加上下文与反例，只在长期复用时考虑维护词汇表。 |
| `grilling` | [审视假设](../skills/requirements/interrogate/SKILL.md) | 与讨论、异步问卷和记录需求共用一张卡，用不同交付形式区分。 |
| `tdd` | [设计测试先行的修复](../skills/engineering/tdd/SKILL.md) | 保留同一输入的失败与通过观察。每轮只处理一个行为再重构。 |

## 合并原则

- 相同决策、不同输出形式可以共用一张卡。例如同步澄清、异步提问和记录取舍都从识别关键歧义开始。
- 决策图回答“要先定什么”，纵向任务回答“定下来后如何单独验收”。两者共用一个计划入口，避免重复加载背景。
- 已确认的术语与高成本取舍可分别维护。可选记录格式参考[需求讨论](https://www.aihero.dev/skills-grill-with-docs)，计划拆分参考[决策路线](https://www.aihero.dev/skills-wayfinder)与[任务拆分](https://www.aihero.dev/skills-to-tickets)。
- 审查、模块设计和复盘分别参考[变更审查](https://www.aihero.dev/skills-code-review)、[代码结构](https://www.aihero.dev/skills-codebase-design)、[复盘](https://www.aihero.dev/skills-retro)。本包按最少必要信息、既有授权和可复测结果组织这些方法。

这些做法不需要下载插件、调用外部模型或写入全局指令。无执行能力时保留可独立使用的文本设计及未验证标记。
