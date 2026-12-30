# agent-skillstack-wei · 路由索引

完整任务从[通用入口](START.md)开始。只想解决一个环节时，复制下方某张技能卡并补任务。只有这一页时可用表中交付要求组织文字答复，不能声称已经读取其他文件。规则本身不授予运行、写入、联网、使用云端、委派或发布权限。

## 选择顺序

1. 先看范围和禁止项，区分要做的动作与被否定、引用的动作。要求安全暂停时先停下推进。
2. 有明确技能或流程就按指定内容处理。多目标按依赖顺序分开，每段保留自己的验收。拿不准时先调查。
3. 无工具时用已提供的文字给出最小可用产物。无受控委派时由当前助手顺序处理。核验用[统一契约](docs/CONTRACT.md)，预期、失败、受阻、未运行与实际通过分开记录。

## 22 条流程

| 目标与入口 | 交付 | 可单独选用的技能 |
| --- | --- | --- |
| [调查](workflows/investigate.md) | 一张假设对照表与优先观察点。 | [复述需求](skills/requirements/in-your-own-words/SKILL.md)、[追问根因](skills/understanding/why/SKILL.md) |
| [缺陷修复](workflows/fix.md) | 复现说明、最小修复方向、前后对照与相邻回归表。 | [追问根因](skills/understanding/why/SKILL.md)、[设计测试先行的修复](skills/engineering/tdd/SKILL.md) |
| [性能优化](workflows/optimize.md) | 有对照组的测量方案、瓶颈假设和回退线。 | [设计可比的测量](skills/verification/benchmark-checklist/SKILL.md)、[划定影响范围](skills/design/blast-radius/SKILL.md) |
| [持续指标优化](workflows/metrics.md) | 逐轮实验记录表，标明候选、唯一变量、观察、保留决定与停止原因。 | [设计可比的测量](skills/verification/benchmark-checklist/SKILL.md)、[复盘过程](skills/collaboration/reflect/SKILL.md) |
| [运行时诊断](workflows/diagnose.md) | 按时间排序的现场线索、候选原因和安全观察方案。 | [梳理实现路径](skills/understanding/how/SKILL.md)、[自主排查](skills/engineering/figure-it-out/SKILL.md) |
| [追踪诊断](workflows/trace.md) | 按请求划分的关键路径、耗时归因与证据缺口。 | [梳理实现路径](skills/understanding/how/SKILL.md)、[汇报核验依据](skills/verification/show-me-your-work/SKILL.md) |
| [功能开发](workflows/feature.md) | 最小行为方案、接口契约、失败恢复和验收矩阵。 | [澄清验收标准](skills/requirements/sharpen/SKILL.md)、[设计模块边界](skills/design/architect/SKILL.md)、[设计测试先行的修复](skills/engineering/tdd/SKILL.md) |
| [重构](workflows/refactor.md) | 分步迁移说明、新旧行为对照和旧入口移除条件。 | [划定影响范围](skills/design/blast-radius/SKILL.md)、[精简实现](skills/engineering/unslop/SKILL.md) |
| [原型](workflows/prototype.md) | 可按步演示的文本原型、所用虚构数据和决策条件。 | [重新界定问题](skills/requirements/reframe/SKILL.md)、[对照评审方案](skills/design/arena/SKILL.md) |
| [UI一致性](workflows/ui.md) | 组件差异表与按影响排序的修正和回归清单。 | [梳理状态图](skills/design/statechart/SKILL.md)、[划定影响范围](skills/design/blast-radius/SKILL.md) |
| [技能编写](workflows/skill-author.md) | 可独立复制的技能正文与三个最小评估样例。 | [设计核验技能](skills/verification/create-verification-skill/SKILL.md)、[面向读者写技术说明](skills/communication/technical-writing/SKILL.md) |
| [技能评估](workflows/skill-eval.md) | 逐例判定表，分开汇总失败、受阻、遗漏与未测。 | [维护核验技能](skills/verification/maintain-verification-skill/SKILL.md)、[汇报核验依据](skills/verification/show-me-your-work/SKILL.md) |
| [PR跟进](workflows/pr-followup.md) | 逐条处置表与未发送的回复草稿。 | [审视假设](skills/requirements/interrogate/SKILL.md)、[落实纠正](skills/collaboration/correct/SKILL.md) |
| [发布](workflows/release.md) | 本地发布说明草稿与放行、暂停、回退判据。 | [划定影响范围](skills/design/blast-radius/SKILL.md)、[面向读者写技术说明](skills/communication/technical-writing/SKILL.md) |
| [长任务](workflows/long-task.md) | 带检查点、停止条件和恢复办法的任务计划。 | [组织任务](skills/navigation/poteto-mode/SKILL.md)、[接手文字上下文](skills/understanding/ketchup/SKILL.md) |
| [自主并行合并](workflows/parallel-merge.md) | 仅给协作提案、集成前检查表和待授权清单。 | [规划协作](skills/collaboration/swarm/SKILL.md)、[划定影响范围](skills/design/blast-radius/SKILL.md) |
| [并行待审](workflows/parallel-review.md) | 各范围的待审清单、证据和未决分歧，不整合变更。 | [规划协作](skills/collaboration/swarm/SKILL.md)、[汇报核验依据](skills/verification/show-me-your-work/SKILL.md) |
| [任务接续](workflows/resume.md) | 可信进度、环境差异、需重核事项与最小接续步骤。 | [接手文字上下文](skills/understanding/ketchup/SKILL.md)、[找回决策依据](skills/understanding/recall/SKILL.md) |
| [安全暂停](workflows/pause.md) | 不改变现场的暂停交接单，包含未知状态。 | [接手文字上下文](skills/understanding/ketchup/SKILL.md)、[限制输出形式](skills/communication/no-prose/SKILL.md) |
| [多阶段计划](workflows/phases.md) | 分阶段计划，每段包含输入、交付、出口、阻断项和回退点。 | [澄清验收标准](skills/requirements/sharpen/SKILL.md)、[设计模块边界](skills/design/architect/SKILL.md) |
| [工作树清理](workflows/worktree-cleanup.md) | 只读分类表。缺少清单时给出待查字段，绝不执行清理。 | [划定影响范围](skills/design/blast-radius/SKILL.md)、[审视假设](skills/requirements/interrogate/SKILL.md) |
| [PR创建](workflows/pr-draft.md) | 仅交付 PR 标题和正文草稿，明确未验证项与待补信息。 | [面向读者写技术说明](skills/communication/technical-writing/SKILL.md)、[汇报核验依据](skills/verification/show-me-your-work/SKILL.md) |

## 36 项技能

### 入口与选用

- [组织任务](skills/navigation/poteto-mode/SKILL.md)　`poteto-mode`　需要确定本轮工作方式，尤其在范围不明确时。
- [选择入口](skills/navigation/poteto-help/SKILL.md)　`poteto-help`　不确定应从哪一项规则开始时。

### 需求

- [复述需求](skills/requirements/in-your-own-words/SKILL.md)　`in-your-own-words`　需要在着手前确认双方对任务理解一致时。
- [澄清验收标准](skills/requirements/sharpen/SKILL.md)　`sharpen`　目标难以判断是否达成，或需求中有模糊程度词时。
- [重新界定问题](skills/requirements/reframe/SKILL.md)　`reframe`　需求直接指定了某个方案，但待解决的问题尚不清楚时。
- [审视假设](skills/requirements/interrogate/SKILL.md)　`interrogate`　有大量未知条件，需要减少无效来回沟通时。

### 理解

- [梳理实现路径](skills/understanding/how/SKILL.md)　`how`　需要弄清一个行为经过哪些模块、状态或转换时。
- [追问根因](skills/understanding/why/SKILL.md)　`why`　现象可以描述但原因仍有争议时。
- [找回决策依据](skills/understanding/recall/SKILL.md)　`recall`　需要从已给的历史片段还原决策时。
- [接手文字上下文](skills/understanding/ketchup/SKILL.md)　`ketchup`　接手已有任务，或需要写下可恢复的进度时。
- [整理视频线索](skills/understanding/ketchup-video/SKILL.md)　`ketchup-video`　已有获准的视频观察、字幕或录屏说明，需要从中提取操作路径时。

### 设计

- [划定影响范围](skills/design/blast-radius/SKILL.md)　`blast-radius`　需要评估一项改动可能波及谁以及怎样恢复时。
- [设计模块边界](skills/design/architect/SKILL.md)　`architect`　需要在实现前明确职责、契约和迁移次序时。
- [对照评审方案](skills/design/arena/SKILL.md)　`arena`　有多个备选方案，需要用统一标准判断取舍时。
- [设计获准的 Bot 界面](skills/design/make-bot-ui/SKILL.md)　`make-bot-ui`　需要为获准的消息助手设计交互界面与可见权限时。
- [梳理状态图](skills/design/statechart/SKILL.md)　`statechart`　交互或业务过程包含多种状态、重试和取消事件时。

### 协作

- [规划协作](skills/collaboration/swarm/SKILL.md)　`swarm`　任务可以切成相互独立、边界可说明的工作时。
- [拟定能力与角色配置](skills/collaboration/setup-pstack/SKILL.md)　`setup-pstack`　需要为宿主拟定模型无关的角色与能力清单时。
- [复盘过程](skills/collaboration/reflect/SKILL.md)　`reflect`　工作已结束或遭遇阻碍，需要从过程里找出可复用的改进时。
- [落实纠正](skills/collaboration/correct/SKILL.md)　`correct`　用户更正了事实、范围、偏好或验收规则时。

### 工程

- [提炼可重复流程](skills/engineering/automate-me/SKILL.md)　`automate-me`　同一套手工步骤频繁出现，并且风险可以被清楚描述时。
- [设计测试先行的修复](skills/engineering/tdd/SKILL.md)　`tdd`　要定义修复或新增行为的最小测试，并规划可核验的前后对照时。
- [减少冗余注释](skills/engineering/no-comments/SKILL.md)　`no-comments`　需要减少冗余注释，或约定新增代码的注释风格时。
- [核查 TypeScript 边界](skills/engineering/typescript-best-practices/SKILL.md)　`typescript-best-practices`　需要检查 TypeScript 代码的类型边界和错误处理时。
- [自主排查](skills/engineering/figure-it-out/SKILL.md)　`figure-it-out`　已被授权自主分析，希望减少无效试错时。
- [精简实现](skills/engineering/unslop/SKILL.md)　`unslop`　想瘦身实现或检查新增差异是否包含无关改动时。

### 验证

- [设计可比的测量](skills/verification/benchmark-checklist/SKILL.md)　`benchmark-checklist`　需要建立可复查的性能对照或评估现有数值可信度时。
- [汇报核验依据](skills/verification/show-me-your-work/SKILL.md)　`show-me-your-work`　需要复核结论或准备验收记录时。
- [设计核验技能](skills/verification/create-verification-skill/SKILL.md)　`create-verification-skill`　想将一次性的行为检查整理成可复用规则时。
- [维护核验技能](skills/verification/maintain-verification-skill/SKILL.md)　`maintain-verification-skill`　已有检查出现误判或检查依据已发生变化时。
- [拟定形式验证规范](skills/verification/create-formal-verification-skill/SKILL.md)　`create-formal-verification-skill`　需要把安全性或活性要求整理为可审查的形式规范时。
- [维护形式验证规范](skills/verification/maintain-formal-verification-skill/SKILL.md)　`maintain-formal-verification-skill`　模型或边界条件已更改，需要判定哪些验证结论受影响时。

### 表达

- [限制输出形式](skills/communication/no-prose/SKILL.md)　`no-prose`　希望直接取得表格、结构化记录或简短答案时。
- [用实例讲解](skills/communication/teach/SKILL.md)　`teach`　需要向特定背景的读者解释机制，或带领读者练习时。
- [直说关键判断](skills/communication/bro/SKILL.md)　`bro`　需要简短、直接又能据此做决定的沟通时。
- [面向读者写技术说明](skills/communication/technical-writing/SKILL.md)　`technical-writing`　需要写操作说明、使用范例或维护指南时。

## 24 条原则

[最小有效改动](principles/README.md#small-change)、[基础数据结构](principles/README.md#data-structures)、[第一性原理](principles/README.md#first-principles)、[检验假设](principles/README.md#hypotheses)、[先减后加](principles/README.md#subtract)、[降低阅读负担](principles/README.md#readability)

[结果导向](principles/README.md#outcomes)、[体验优先](principles/README.md#experience)、[比较方案](principles/README.md#tradeoffs)、[重复工作工具化](principles/README.md#tooling)、[领域模型](principles/README.md#domain)、[边界校验](principles/README.md#boundaries)

[类型安全](principles/README.md#types)、[幂等](principles/README.md#idempotence)、[迁移后清旧接口](principles/README.md#retire)、[消除共享状态](principles/README.md#isolate)、[真实运行证明](principles/README.md#evidence)、[根因修复](principles/README.md#root-cause)

[分阶段核验](principles/README.md#stages)、[测试可观察行为](principles/README.md#behavior)、[解释测量数字](principles/README.md#measure)、[管理上下文](principles/README.md#context)、[可逆自主/必要请示](principles/README.md#permission)、[经验编码为测试与约束](principles/README.md#encode)

## 宿主适配

可把一段[通用提示](adapters/generic.md)、[Codex 提示](adapters/codex.md)、[Claude 提示](adapters/claude.md)、[Cursor 提示](adapters/cursor.md)或 [DSH 提示](adapters/dsh.md)放在任务前。每份都是本轮可复制的文字，不要求安装或写入全局设置。
