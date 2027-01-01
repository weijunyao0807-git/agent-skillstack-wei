# agent-skillstack-wei · 第三轮 / Round 3

[离线图表 / Charts](report.html) · [主实验 / Primary data](turns.jsonl) · [修正复测 / Follow-up](followup/turns.jsonl) · [隔离检查 / Isolation](isolation.json)

主实验没有跑赢无包。第三轮文字版平均多用 7.95% Token，直接附代码多用 59.27%。前者虽未打开技能文件，入口描述仍随多轮历史计入输入。后者每条轨迹重复读取 4 个已附定义，原本想省掉的两次调用都发生了。

独立复测中，修正版平均比无包少用 3.00% Token，耗时少 18.24%。修正版在路由和打包两题减少了用量和时间。升级题仍重读 4 个定义，比无包更耗 Token。三组都在升级任务最后一轮未通过，均为 2/3 条完整通过。已取得文件证据，但没有保留原始回答，无法区分补丁内容、格式与严格校验的影响。只宜按需试用，不能认定普遍省时或质量等效。

The text-only entry and appended excerpts both cost more than no package in A. Excerpts were fetched twice. On fresh tickets in B, marking already-read definitions reduced both metrics on routing and packaging. All three arms failed the last upgrade patch despite having evidence. Responses were not retained, so the exact cause is unknown. Three tickets cannot establish general savings or quality parity.

## A · 原协议 / Frozen suite

Arm | n | Passed | Mean tokens | Δ vs None | Mean seconds | Δ vs None | Calls | Duplicates
---|---:|---:|---:|---:|---:|---:|---:|---:
无包 / none | 9 | 9 | 4,094.667 | +0.00 (+0.00%) | 12.559 | +0.00 (+0.00%) | 18 | 0
第二轮 / r2 | 9 | 9 | 4,405 | +310.33 (+7.58%) | 13.328 | +0.77 (+6.12%) | 18 | 0
第三轮文字 / native | 9 | 9 | 4,420.333 | +325.67 (+7.95%) | 13.249 | +0.69 (+5.49%) | 18 | 0
直接附片段 / context | 9 | 9 | 6,521.667 | +2,427.00 (+59.27%) | 13.257 | +0.70 (+5.56%) | 18 | 36

第三轮文字 / native　Token +325.67 (+7.95%)　时间 / s +0.69 (+5.49%)　同题两项都更低 / Both lower 0/9

直接附片段 / context　Token +2,427.00 (+59.27%)　时间 / s +0.70 (+5.56%)　同题两项都更低 / Both lower 0/9

## B · 独立复测 / New regressions

Arm | n | Passed | Mean tokens | Δ vs None | Mean seconds | Δ vs None | Calls | Duplicates
---|---:|---:|---:|---:|---:|---:|---:|---:
无包 / none | 3 | 2 | 4,080 | +0.00 (+0.00%) | 12.621 | +0.00 (+0.00%) | 6 | 0
直接附片段 / context | 3 | 2 | 6,516 | +2,436.00 (+59.71%) | 13.939 | +1.32 (+10.44%) | 6 | 12
标明已读 / fixed | 3 | 2 | 3,957.667 | -122.33 (-3.00%) | 10.319 | -2.30 (-18.24%) | 2 | 4

标明已读 / fixed　Token -122.33 (-3.00%)　时间 / s -2.30 (-18.24%)　同题两项都更低 / Both lower 2/3

## 口径与限制 / Methods and limitations

A 与 B 分开统计。每条轨迹在独立临时会话里连续完成三轮，先诊断，再提交最小补丁，最后处理新的关联回归。任务使用仓库第二轮版本的真实 Python 文件，在本地副本注入可控故障。A 为三个固定工单，每组各重复三次，轮换顺序。B 为三个新工单，每组每题一次，六处故障均不同。两组任务都明确给出 file.py::symbol 位置，适合定点提取，不能推广到未知故障、跨语言项目或真实生产工单。

A and B are independent. A rotates four configurations across three tickets with three trials each. B uses six new faults across three new tickets, one trial per configuration per ticket. Each temporary session diagnoses a seeded regression in actual repository code, proposes a patch, then handles a second regression. Explicit Python symbol references favor targeted extraction. These results do not cover open-ended production debugging.

A 的 none 不提供技能，r2 提供第二轮描述，native 提供第三轮描述，context 在 native 基础上把定义直接附于任务末尾。B 的 none、context 保持相同方式，fixed 通过 --prepare 把源码置于任务之前，标注本轮已读取，不重复请求，缺失或冲突时仍可查。模型可以调用相同的只读文件工具。纯文字安装不会自动运行这个辅助工具。

A compares no skill, round 2 description, round 3 description, and round 3 plus appended excerpts. B tests no skill, appended excerpts and --prepare, which places the already-read definitions before the task with guidance to retrieve only gaps. All models have the same read-only file interface. The optional host helper is separate from the native text installation.

依据实际读到的定义与回答评分。诊断需定位函数和故障行。补丁必须能在目标函数中唯一替换、与可信参考实现的语法树一致，随后在本地运行参考源码的回归检查。该限制会拒绝部分等效写法，避免执行模型提供的任意代码。三轮全对才算通过。失败计入分母，修复未通过就恢复参考实现再继续。失败轮数是需要纠正的次数，不代表模型内部返工。第三轮处理新故障，不计返工。

Scoring requires source evidence, the faulty function and exact line, then unique edits matching the trusted reference AST and passing local regression checks on the restored reference. This rejects some equivalent fixes without executing arbitrary generated code. All three turns must pass. Failures remain in the denominator. Internal rework is unknown, and the third turn is new work.

本机 Codex CLI 0.180.0-alpha.5.1，gpt-6.3-astra，默认速度，逐轮请求 low。独立隔离会话禁用继承环境和内置工具。A 同配置抽查 instructionSources 为空，不追溯声称每条都记录过。B 逐条检查为空。无包指没有提供技能描述或文件。既往 A 开头四条从已保存记录接续，未重跑，跨时段服务延迟可能影响耗时。隔离接口不同于第二轮普通 CLI，绝对数不可跨轮直接比较。

Local CLI 0.180.0-alpha.5.1, gpt-6.3-astra, default tier, low requested per turn. Isolated dynamic tools with no inherited environments. A matching startup probe reported zero instruction sources. B checked each session. Four earlier A trajectories were retained without reruns. Service latency across time periods may vary. Different interfaces preclude comparing absolute costs with round 2.

用量来自 thread/tokenUsage/updated 累计值逐轮相减。总 Token 等于输入加输出，缓存计入输入一次。计时含本地片段准备、模型工具往返和答案验收，不含进程启动、建会话、重置副本和预置故障。工具调用按批计，重复调用按同轮相同参数计，重复项为相同版本下重复提供的定义或文件。预读为本地读取的源码文件数，与模型读文件调用分开。未做费用换算。

Token totals are differences of cumulative usage, input plus output including cached input once. Timing includes excerpt preparation, model turns, tools and grading, excluding startup, workspace reset and fault seeding. Calls count batches, repeated calls count identical arguments within a turn, and duplicate items count repeated delivery of the same version. Local preprocessing reads are separate. No monetary cost inferred.
