# agent-skillstack-wei · 通用 AI 工程技能栈

一份可用于不同编程助手的离线工程技能整合包。它提供文本规则和工作流，按任务选择方法、限定操作范围并输出可复核的结果；不是模型、外部插件，也不会自行运行工程任务。

## 内容

- 36 项独立规则卡，按入口、需求、理解、设计、协作、工程、核验、表达分类。
- 22 条完整工作流，包括调查、修复、开发、重构、性能、验证、接续、发布与安全暂停。
- 24 条工程原则，配具体的 自查 项。
- 五种文字适配（Codex、Claude、Cursor、DSH、通用），使用相同的核心资料，不绑定模型或终端。
- 可选的 Python 标准库助手，可查阅索引、生成任务提示和验收清单。不联网、不启动子进程、不操作目标项目，不把自报结果当作真实验收。

完整目录见[路由索引](ROUTES.md)和[工程原则](principles/README.md)，权限、输入和验收格式见[统一契约](docs/CONTRACT.md)。

## 使用方法

**Codex：** 安装本地构建的单一技能后，在新的对话轮次中输入：

    $agent-skillstack-wei 请协助我调查重复保存的缺陷，先复现并核对最小修复方案。

配置文件入口为 [SKILL.md](SKILL.md)。独立规则卡仅作为内部参考资料，不应另行注册。任务若未获执行许可，则只交付文字方案。

**其他 Agent、IDE 或纯对话：** 复制[通用入口](START.md)全文，接上当前任务即可。或在可访问本包的环境中指定一张规则卡或一条流程；无法读文件时直接复制所需的卡片。各宿主的[适配前缀](adapters/README.md)仅改变文字交互方式，并未注册原生技能或插件。没有工具时仍可使用纯文本版本。

**可选工具：** 本地有 Python 3.10+ 时，从本目录运行命令即可，无须安装第三方依赖。输入请使用短的脱敏样例。

    python -B flow.py check
    python -B flow.py list skills
    python -B flow.py show tdd
    python -B flow.py plan "修复收藏按钮重复添加的问题" --assistant codex
    python -B flow.py skill tdd "为重复保存设计失败测试" --format json

默认是文字输出；加上 --format json 可用于程序读取。--flow 可覆盖自动路由；--cap 只声明宿主已有能力，不能调用工具或授予权限；--result 只记录用户提供的观察。

## 构建与本地检查

    python -B -m unittest discover -s tests -v
    powershell -File tests/windows.ps1
    python -B tools/package.py zip
    python -B tools/package.py codex

ZIP 源码归档名称为 agent-skillstack-wei.zip；Codex 原生安装目录构建在 dist/agent-skillstack-wei。构建程序只写入明确清单，没有网络或自动安装功能，拒绝覆盖不同内容。源码包可供任意助手读取；原生安装构建会把内部规则卡改为 rule.md 并同步所有链接，使宿主只发现根部的一项 SKILL.md。只把构建目录复制至已获用户许可的 Codex skills 路径，不要复制整个源码目录。

测试覆盖注册表完整性、路由、双语输入、文字约束、只读审计、降级、Windows 命令、打包清单和原生入口。宿主能否读取、执行、调用模型或完成任务，仍须在实际宿主中验证；其他平台的文字适配不等于其原生插件兼容性。

## 来源与归属

设计灵感来自 Lauren Tan（@poteto）的 pstack 能力清单：固定快照 [Cursor plugins / pstack (aa9d1df)](https://github.com/cursor/plugins/tree/aa9d1dfec8a1e0a24e6cd71fb4f85d8ce66e75cb/pstack)，参考项目标注 MIT。这里保留易对应的能力标识，独立编写规则、流程、示例、注册表和本地工具；未下载、运行、安装或复制原 pstack 实现。本包不是 Cursor、Lauren Tan 或 OpenAI 的官方插件。
