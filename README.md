# agent-skillstack-wei · 通用 AI 工程技能栈

[English](https://github.com/weijunyao0807-git/agent-skillstack-wei/blob/main/README.en.md) · [发行记录](https://github.com/weijunyao0807-git/agent-skillstack-wei/releases) · [贡献指南](https://github.com/weijunyao0807-git/agent-skillstack-wei/blob/main/CONTRIBUTING.md)

只有多步骤的设计、排查、重构或验证任务才默认使用 agent-skillstack-wei，无需点名。闲聊、简单问答、状态查询、单行小改和简单安装确认直接处理，不加载技能。用户点名本包时使用，明确要求跳过或指定其他方法时从其选择。 每个任务最多一张卡或一条流程。复用会话中已有的有效内容，已授权范围不重复请示。

## 安装与下载

**目前公开的安装版本： [R3 fixed 研究预发布版](https://github.com/weijunyao0807-git/agent-skillstack-wei/releases/tag/r3-fixed-2027.01.02)。** 这不是正式稳定版，也不会自动替换现有安装。源码、发行附件及实验资料均可免费查看。

- [可执行安装包 agent-skillstack-wei.zip](https://github.com/weijunyao0807-git/agent-skillstack-wei/releases/download/r3-fixed-2027.01.02/agent-skillstack-wei.zip)
- [单技能原生目录压缩包](https://github.com/weijunyao0807-git/agent-skillstack-wei/releases/download/r3-fixed-2027.01.02/agent-skillstack-wei-native.zip)
- [SHA-256 校验文件](https://github.com/weijunyao0807-git/agent-skillstack-wei/releases/download/r3-fixed-2027.01.02/SHA256SUMS.txt)

下载后对照校验文件核对 SHA-256（Windows PowerShell：`Get-FileHash .\agent-skillstack-wei.zip -Algorithm SHA256`）。GitHub 自动生成的 Source code ZIP 不是可执行安装包。使用 Python 3.10+，先在可信的安装包目录查看安装选项，再按需安装：

```shell
python -IBS agent-skillstack-wei.zip --help
python -IBS agent-skillstack-wei.zip
```

默认离线安装到当前用户的 Codex 技能目录，识别 `CODEX_HOME`。相同版本直接跳过，已知的未修改旧版可以更新，同名自定义内容保留。安装只写入本包的文字和入口元数据，不改全局指令。其他支持同类技能目录的宿主可通过 `--skills-dir` 指定目标。新助手是否会自动选用取决于宿主能否发现并加载这些规则。

## 内容

以下为本仓库核心文字规则栈的结构；实际安装版本以 R3 fixed 发行附件及其内附说明为准。

- 36 项独立规则卡，按入口、需求、理解、设计、协作、工程、核验、表达分类。
- 22 条完整工作流，包括调查、修复、开发、重构、性能、验证、接续、发布与安全暂停。
- 24 条工程原则，每条附一个自查问题。
- 五种文字适配（Codex、Claude、Cursor、DSH、通用），使用相同的核心资料，不绑定模型或终端。
- 可选的 Python 标准库助手，可查阅索引、生成任务提示和验收清单。不联网、不启动子进程、不操作目标项目，不把自报结果当作真实验收。

完整目录见[路由索引](ROUTES.md)和[工程原则](principles/README.md)，权限、输入和验收格式见[统一契约](docs/CONTRACT.md)。

## 如何选用

| 当前需要 | 一个入口 | 交付重点 |
| --- | --- | --- |
| 澄清“预留”和“确认”的区别 | [审视假设](skills/requirements/interrogate/SKILL.md) | 术语、反例，必要时拟决策记录 |
| 把讨论落到验收 | [澄清验收标准](skills/requirements/sharpen/SKILL.md) | 带编号的最小规格和非目标 |
| 大任务先做什么 | [多阶段计划](workflows/phases.md) | 决策依赖、可独立演示的小任务和阻塞条件 |
| 调整模块边界 | [重构](workflows/refactor.md) | 对照调用方需要知道的细节，验证新旧行为 |
| 检查变更 | [并行待审](workflows/parallel-review.md) | 默认顺序完成规格与质量两项审查，分别给结论 |
| 让同类失误更早暴露 | [复盘过程](skills/collaboration/reflect/SKILL.md) | 选择一处改进和两类复测样本 |

按当前目标选一行即可。直接使用文字时，单张卡或单条流程已经包含必要判据。CLI 的 `plan` 也可直接命中单张卡，此时 JSON 中 `workflow` 为空，`path` 指向所选卡片。显式指定 `--flow` 可固定流程。

## 使用方法

**Codex**　安装后新对话可以直接说“调查重复保存的缺陷，设计最小修复与回归用例”。入口为 [SKILL.md](SKILL.md)，不需要逐一注册规则卡。用户也可明确指定使用或跳过某项流程。

**其他 Agent、IDE 或纯对话：** 复制[通用入口](START.md)全文，接上当前任务即可。或在可访问本包的环境中指定一张规则卡或一条流程；无法读文件时直接复制所需的卡片。各宿主的[适配前缀](adapters/README.md)仅改变文字交互方式，并未注册原生技能或插件。没有工具时仍可使用纯文本版本。

**可选工具：** 本地有 Python 3.10+ 时，从本目录运行命令即可，无须安装第三方依赖。输入请使用短的脱敏样例。

    python -B flow.py check
    python -B flow.py list skills
    python -B flow.py show tdd
    python -B flow.py plan "修复收藏按钮重复添加的问题" --assistant codex
    python -B flow.py skill tdd "为重复保存设计失败测试" --format json

默认是文字输出；加上 --format json 可用于程序读取。--flow 可覆盖自动路由；--cap 只声明宿主已有能力，不能调用工具或授予权限；--result 只记录用户提供的观察。

## 构建与本地检查

如要复现 R3 fixed 发行附件，使用 [固定源码提交 a0285e09](https://github.com/weijunyao0807-git/agent-skillstack-wei/tree/a0285e09bb75c7e3c95534682e43ff197cb1fabf) 的干净源码目录，而非含评测归档的 main。开发中候选、评测归档与发行附件相互独立。

    python -B -m unittest discover -s tests -v
    powershell -File tests/windows.ps1
    python -B tools/package.py zip
    python -B tools/package.py codex

ZIP 源码归档名称为 agent-skillstack-wei.zip；Codex 原生安装目录构建在 dist/agent-skillstack-wei。构建程序只写入明确清单，没有网络或自动安装功能，拒绝覆盖不同内容。源码包可供任意助手读取；原生安装构建会把内部规则卡改为 rule.md 并同步所有链接，使宿主只发现根部的一项 SKILL.md。只把构建目录复制至已获用户许可的 Codex skills 路径，不要复制整个源码目录。

测试覆盖注册表完整性、路由、双语输入、文字约束、只读审计、降级、Windows 命令、打包清单和原生入口。宿主能否读取、执行、调用模型或完成任务，仍须在实际宿主中验证；其他平台的文字适配不等于其原生插件兼容性。

## 兼容与验证

| 宿主 / 模式 | 支持范围 |
| --- | --- |
| Codex | 单一原生技能入口，实际发现和调用仍需目标宿主验证 |
| Claude、Cursor、DSH 等 | 文字适配或直接提供规则卡，不代表各宿主均支持原生插件 |
| Python 助手 | Python 3.10+，标准库、本地运行 |
| Windows | 提供 PowerShell 冒烟测试；以本机执行许可为准 |

[七轮实验与逐次数据](docs/evaluations/README.md) 已公开；R3 fixed 为暂选研究候选，试验范围、通过标准、敏感性和反例均按轮次独立报告。R3 fixed 的部分实验使用明确启用的本地预处理辅助工具，普通文字技能不会自动执行该脚本。结果不能推广为普遍省 Token、节省费用或提高任务成功率的承诺。项目维护资料：[更新记录](https://github.com/weijunyao0807-git/agent-skillstack-wei/blob/main/CHANGELOG.md) · [发行与验证清单](https://github.com/weijunyao0807-git/agent-skillstack-wei/blob/main/docs/RELEASING.md) · [安全与隐私](https://github.com/weijunyao0807-git/agent-skillstack-wei/blob/main/SECURITY.md)。核心规则以简体中文为主，项目入口和维护资料提供中英双语。

## 来源与归属

需求、架构、拆分、审查与复盘参考 Matt Pocock 的 [AI Hero 方法目录](https://www.aihero.dev/skills)及[公开项目说明](https://github.com/mattpocock/skills)。[27 项逐项对照](docs/METHODS.md)记录采用、合并和省略的理由，仅用于维护。没有安装或运行第三方技能，也不依赖其文件或服务。

设计灵感来自 Lauren Tan（@poteto）的 pstack 能力清单：固定快照 [Cursor plugins / pstack (aa9d1df)](https://github.com/cursor/plugins/tree/aa9d1dfec8a1e0a24e6cd71fb4f85d8ce66e75cb/pstack)，参考项目标注 MIT。这里保留易对应的能力标识，独立编写规则、流程、示例、注册表和本地工具；未下载、运行、安装或复制原 pstack 实现。本包不是 Cursor、Lauren Tan 或 OpenAI 的官方插件。

## 开源许可

本包自身可授权的原创部分采用 [MIT 许可证](LICENSE.md)，允许使用、修改和分发（须保留版权和许可声明）。上游作者、来源及完整 MIT 许可见 [第三方声明](THIRD_PARTY_NOTICES.md)。本项目为独立维护的工程技能整合与适配，不宣称上游方法论为原创，也不代表原作者认可。源码包及原生安装包均随附两份许可文件。
