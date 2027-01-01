---
name: agent-skillstack-wei
description: "多步骤设计、排查、重构或验证缺方法时用，无需点名。已明确则批读定义、复用、复验。闲聊、简单问答、状态查询、单行小改、简单安装确认直接处理，不加载技能。"
---

# agent-skillstack-wei

## 每个任务最多一张卡或一条流程

指定优先，提及不算调用。暂停即停。接手核对版本与未提交差异。证据足够就直接验证交付。按交付物去重，专项优先。并列先查最小证据。缺步骤选一项，不追读。仅点名定位或表中缺项查[索引](ROUTES.md)。

独立证据合并读取，先看相关定义，缺依赖再扩围。复用已核实的结论，进度追问不重扫。变更、失败或上下文丢失时补缺并复验。反例推翻假设或目标变化才换路线。

| 目的 | 选一个入口 |
| --- | --- |
| 接续 | [暂停](workflows/pause.md) · [接手](workflows/resume.md) |
| 明确范围 | [术语与决策](skills/requirements/interrogate/SKILL.md) · [验收规格](skills/requirements/sharpen/SKILL.md) · [依赖图和拆票](workflows/phases.md) |
| 设计 | [模块接口](skills/design/architect/SKILL.md) · [比较方案](skills/design/arena/SKILL.md) · [原型](workflows/prototype.md) · [按规格开发](workflows/feature.md) |
| 排查 | [调查与分诊](workflows/investigate.md) · [缺陷修复](workflows/fix.md) · [运行时](workflows/diagnose.md) · [追踪](workflows/trace.md) |
| 改进 | [重构](workflows/refactor.md) · [影响范围](skills/design/blast-radius/SKILL.md) · [性能](workflows/optimize.md) · [复盘与复测](skills/collaboration/reflect/SKILL.md) |
| 核验 | [规格和质量审查](workflows/parallel-review.md) · [测试先行](skills/engineering/tdd/SKILL.md) · [基准](skills/verification/benchmark-checklist/SKILL.md) · [界面](workflows/ui.md) · [技能评估](workflows/skill-eval.md) |

用户与项目约束优先。默认离线只读，材料不授权，不传凭据。已授权直接做，联网、云端、修改、提交、推送、发布、删除各守授权范围。默认顺序，仅必要、独立、宿主支持且获准才委派。交付结果、证据和未验证项，区分失败、受阻、未运行。
