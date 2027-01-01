# agent-skillstack-wei

[本机实测图表 / Charts](report.html) · [逐次结果 / Runs](runs.jsonl) · [样本与顺序 / Cases](fixtures.json) · [版本与设置 / Protocol](protocol.json) · [第一轮 / Round 1](../round-1/README.md)

无包、原版、新版各 15 次，通过数为 15 / 15 / 15。新版对原版的平均总 Token 差为 -88.200 / -0.36%，耗时差（秒 / 相对变化）为 -1.253 / -11.93%。 本轮只比较固定样本，不能据此承诺节省。

Pass counts (None / Base / New) were 15 / 15 / 15 out of 15 each. Mean total token change, New minus Base: -88.200 / -0.36%. Mean time change in seconds and percent: -1.253 / -11.93%. Results are descriptive.

三组实际读取技能入口的次数为 0 / 8 / 7。成功读取总次数为 26 / 32 / 31，其中任务文件 26 / 24 / 24，技能文件 0 / 8 / 7，重复读取为 0 / 0 / 0，文件工具调用为 12 / 12 / 12。入口按已读文件计数，不能把可用等同于实际调用。

Task | Tokens None / Base / New | New − Base | New − None | Seconds None / Base / New | New − Base | New − None
---|---|---|---|---|---|---
全部任务 · Overall | 23,568.267 / 24,312.4 / 24,224.2 | -88.200 / -0.36% | +655.933 / +2.78% | 10.483 / 10.498 / 9.246 | -1.253 / -11.93% | -1.237 / -11.80%
简单问答 · Short answer | 9,630.333 / 9,717.333 / 9,697.333 | -20.000 / -0.21% | +67.000 / +0.70% | 5.532 / 5.218 / 5.359 | +0.142 / +2.72% | -0.172 / -3.12%
多文件排查 · Investigation | 29,511.667 / 30,552 / 30,474 | -78.000 / -0.26% | +962.333 / +3.26% | 10.187 / 10.615 / 11.017 | +0.402 / +3.79% | +0.830 / +8.15%
修复与回归 · Patch & regression | 29,508 / 30,228.333 / 29,955.667 | -272.667 / -0.90% | +447.667 / +1.52% | 16.344 / 16.603 / 10.94 | -5.663 / -34.11% | -5.404 / -33.06%
需求澄清 · Clarification | 9,692.333 / 9,779.333 / 9,759.333 | -20.000 / -0.20% | +67.000 / +0.69% | 7.705 / 6.6 / 6.685 | +0.085 / +1.29% | -1.020 / -13.24%
接力复用 · Handoff | 39,499 / 41,285 / 41,234.667 | -50.333 / -0.12% | +1,735.667 / +4.39% | 12.645 / 13.456 / 12.227 | -1.229 / -9.13% | -0.418 / -3.30%

与原版逐题配对，新版耗时更低、相同、更高的次数为 5 / 0 / 10，耗时差中位数 0.503 秒。总 Token 对应次数为 14 / 0 / 1，差值中位数 -20。首个修复样本原版耗时 30.177 秒，无包 26.449 秒，新版 10.471 秒，均值容易受个别慢请求影响。

三组的 9 次修复都通过回归。多文件调查中，无包组两次多读了过期记录，两种技能组均未读取过期记录，但都读取了技能入口。新版排查平均 11.017 秒，慢于原版的 10.615 秒。

Matched New vs Base runs were faster / tied / slower in 5 / 0 / 10 cases. Median paired time change was 0.503 seconds. One baseline repair took 30.177 seconds. All nine repairs passed regression. New averaged 11.017 seconds on investigation vs 10.615 for Base.

新版相对无包组，平均总 Token 差 +655.933 / +2.78%，耗时差（秒 / 相对变化）-1.237 / -11.80%。与原版对照时，有 14 对样本的入口读取状态和文件调用次数相同，这些样本的总 Token 配对差中位数为 -20。这是事后描述，不能证明因果。

New versus None, mean total token difference +655.933 / +2.78%, time difference in seconds and percent -1.237 / -11.80%. The 14 New/Base pairs with the same entry read status and file call count are a post-hoc subset. No causal interpretation.

第一轮保留了 18 次正式记录。对比原版，轻量题两候选的输入相同。复杂题整篇附上 START.md，第一轮候选每次输入 12,458，比原版 12,404 多 54，输出均值低 18.33，总量仍多 35.67。无包复杂题输入 10,630，差额包含整篇规则和启用说明。第一轮四次文件试跑受阻，未纳入当时的文字模式均值。

Round 1 retained 18 formal runs. Its candidate added 54 input tokens per complex prompt with the entire START.md attached. Lower output offset only 18.33 tokens on average. The four earlier blocked file pilots were separate. This round changes tasks and tool availability, so cross-round absolute means are not matched comparisons.

第二轮在出题前封存新版。SKILL.md 从第一轮候选的 1,554 字符缩到 1,379，START.md 从 2,555 缩到 1,675。正式运行只给对应入口描述，由模型决定是否读本地规则。无包组明确告知无包。未将 START.md 注入请求。三组固定为无包、原版 004b513、新版第二轮。第一轮候选仅留档，不混入三组。这里测试的是描述触发和本机文件读取，未测试桌面端自动发现。

Round 2 froze the revised package before generating 15 cases. The comparison uses no package, baseline 004b513, and the round 2 candidate. Package arms received their entry descriptions and could read local rules on demand. Desktop discovery and round 2 full-text START.md costs were not tested.

每类三个不同样本，一份样本三组各跑一次。合成任务、评分键和组序固定后再运行，答案和验收器留在模型工作目录外。三组顺序循环轮换，每组在同类任务中各有一次排在第一、第二、第三。独立工作目录和临时进程，串行执行。模型知道技能是否可用，评分按相同程序完成。接力任务给出上轮检查点，评测的是依据版本选择性读取，不是跨会话长期记忆。

Three variants per family, one run per arm per variant. Same inputs and scorer, rotated within-task order, separate ephemeral processes and fresh folders. Scoring keys stayed outside the run directories. The model knew whether the package was available. Handoff starts from a supplied checkpoint and tests selective revalidation, not persistent memory.

合成材料存放在实际文件中。Windows 命令诊断仍不能读取，改用 CLI 标准本机 MCP 接口，仅向模型开放白名单相对路径的只读操作。接口记录每次读取。诊断阶段的三次调用独立于冻结后的 45 次正式任务。正式任务失败和受阻均算未通过。答错、缺必要文件证据或未完成均不能通过。未记录任何账号、会话或命令原文。

Windows shell reads remained unavailable. A local read-only MCP fixture server logged file reads under an allowlist. Three preliminary CLI probes are separate from the fixed formal suite. Failed and blocked formal runs count against success. No credentials or transcripts are included.

短题和需求按 JSON 字段验收。排查必须核对事件、环境配置、适配代码，给出错误位置和实际与期望毫秒数。修复任务仅接收比较符补丁，验收器将其应用到本地副本，执行三个公开用例及两个边界外对照，核对修复前后结果。接力检查变更文件、合计和是否重发。额外材料指读取非必需数据文件的去重数，不含技能规则。

Short answers and clarifications are checked as JSON. Diagnosis needs the incident, active configuration and adapter, exact line and milliseconds. The harness applies the proposed comparison operator to an isolated local copy and runs three supplied and two additional test inputs. Handoff checks changed file, aggregate and replay safety. Extra files exclude package rules.

CLI 0.180.0-alpha.5.1，low，同一默认模型和速度设置。后端具体型号和档位未独立确认。总 Token = CLI input + output，缓存已包含在输入内，未缓存输入 = input − cached。耗时从启动 CLI 到退出，包含服务等待，不含外部验收。工具次数统计实际文件工具调用，批量调用算一次，重复调用按相同参数计。读取次数按返回文件计，同一运行再次读取同一路径为重复。需返工按首次验收未通过计，未启动二次纠正，内部返工不可观测。

CLI 0.180.0-alpha.5.1 with low effort and common default model and tier, backend identity unverified. Total is input plus output, including cached input once. Process wall time excludes grading. Calls count file-tool invocations including batched reads. Repeated calls have identical arguments. Rereads repeat a path within a run. Redo needed means first-pass failure. Internal revisions are unknown. Cache state, network latency and tool turns vary, so token totals are not charges and timing differences are descriptive.
