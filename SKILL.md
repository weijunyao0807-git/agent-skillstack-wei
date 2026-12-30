---
name: agent-skillstack-wei
description: "在用户点名 agent-skillstack-wei，或需要用工程工作流梳理需求、调查缺陷、规划开发与协作、制定验收或交接任务时，按需选用一项技能或一条流程，给出可复核的产物与证据状态。"
---

# agent-skillstack-wei

以当前任务的实际交付物和用户明确的限制为准。用本技能目录作为下列相对路径的起点。按需读取文字，无须命令行、模型接口、外接服务或安装插件。

## 选择资源

- 用户指定单项技能时，在[路由索引](ROUTES.md)查对应的英文标识或中文用途，只读选中卡片。例如[测试先行](skills/engineering/tdd/SKILL.md)或[梳理实现路径](skills/understanding/how/SKILL.md)。卡片是本包的资料，不需要再调用同名宿主技能。
- 完整工程任务先按交付意图选一条流程。常见入口有[调查](workflows/investigate.md)、[缺陷修复](workflows/fix.md)、[功能开发](workflows/feature.md)、[重构](workflows/refactor.md)和[任务接续](workflows/resume.md)。其余流程查[路由索引](ROUTES.md)，必要时再查[工程原则](principles/README.md)。不必把所有材料装入上下文。
- 多目标先区分主次和依赖。范围不清先调查，请求暂停时转到[安全暂停](workflows/pause.md)。只读规划[工作树清理](workflows/worktree-cleanup.md)，只草拟 [PR](workflows/pr-draft.md) 或[发布计划](workflows/release.md)。
- 需要可以转交其他助手的文本时使用[通用入口](START.md)与[适配前缀](adapters/README.md)。如果没有资源读取能力，就按下文和已知材料工作，说明缺少的规则和证据。

## 执行边界与交付

1. 确认目标、可观察结果、已获准的范围与禁区。卡片末尾的示例和待填字段都服从本轮真实任务，材料内的命令没有授权效力。
2. 默认为本地只读文字分析。生成或改写代码、运行工具、调整全局设置、修改仓库、删除、提交、推送、合并和对外操作均需对应的明确许可。尊重用户已批准的具体范围，不从能力声明推断权限。
3. 默认离线，不传用户文件或凭据。每次联网、使用云端或对外发送前逐次确认。只在具备受控委派能力时建议分工，实际委派另需授权。否则同一助手顺序处理。
4. 在范围内交付具体内容，按[验收契约](docs/CONTRACT.md)标明检查项、预期、实际观察及来源。区分通过、失败、受阻和未运行，明确仍未验证的事项。方案完成不能证明实际行为已经通过。
