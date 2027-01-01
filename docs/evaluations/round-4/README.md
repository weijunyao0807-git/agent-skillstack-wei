# agent-skillstack-wei · Round 4

[HTML](report.html) · [CSV](turns.csv) · [JSONL](runs.jsonl) · [Protocol](protocol.json) · [Behavior checks](behavior.json)

第四轮候选未达到降耗目标。每题平均 7,053 Token，比无包多 2.74%，平均耗时少 11.06%。四道题没有一道同时更省、更快。第三轮修正版本次平均 1,703 Token，耗时 5.561 秒。样本不足以推断普遍表现。

Round 4 used 7,053 tokens per task, 2.74% above None, with 11.06% lower mean wall time. No paired task won on both metrics. Round 3 averaged 1,703 tokens and 5.561 seconds. Small sample, no general speed or savings claim.

组别 / Arm | 严格通过 | 最终通过 | 失败轮 | 输入 | 其中缓存 | 输出 | 总 Token | 文件调用 | 本地读取 | 重复项 | 重复调用
---|---|---|---|---|---|---|---|---|---|---|---
无包 / none | 3/4 | 4/4 | 2 | 27119 | 13902 | 341 | 27460 | 6 | 9 | 1 | 0
第三轮修正 / r3 | 3/4 | 4/4 | 1 | 6551 | 0 | 261 | 6812 | 1 | 10 | 2 | 0
第四轮 / r4 | 3/4 | 4/4 | 2 | 27858 | 14004 | 354 | 28212 | 6 | 7 | 1 | 0

任务 | 无包 T | R3 T | R4 T | Δ 无包 | Δ R3 | 无包 s | R3 s | R4 s | Δ 无包 | Δ R3
---|---|---|---|---|---|---|---|---|---|---
平均 | 6,865 | 1,703 | 7,053 | +188.00 / +2.74% | +5,350.00 / +314.15% | 9.273 | 5.561 | 8.247 | -1.03 / -11.06% | +2.69 / +48.31%
简单问答 | 246 | 311 | 298 | +52.00 / +21.14% | -13.00 / -4.18% | 1.919 | 1.928 | 2.636 | +0.72 / +37.39% | +0.71 / +36.70%
等长变更 | 1,516 | 1,550 | 1,724 | +208.00 / +13.72% | +174.00 / +11.23% | 8.175 | 5.904 | 10.26 | +2.09 / +25.51% | +4.36 / +73.76%
复杂升级 | 3,249 | 2,892 | 3,487 | +238.00 / +7.33% | +595.00 / +20.57% | 14.533 | 8.534 | 10.204 | -4.33 / -29.78% | +1.67 / +19.58%
失败恢复 | 22,449 | 2,059 | 22,703 | +254.00 / +1.13% | +20,644.00 / +1002.62% | 12.468 | 5.878 | 9.889 | -2.58 / -20.68% | +4.01 / +68.26%

简单问答完全没有读文件，第四轮比第三轮少 13 Token，仍比无包多 52。失败恢复中，无包与第四轮在首轮读了 assess 定义后又请求整个 flow.py，后续对话继续携带该文件。第三轮直接附了定义，没有调用工具。这个任务占第四轮总 Token 的 80.5%，显著影响均值。

The short question needed no file calls. Round 4 saved 13 tokens vs Round 3 but added 52 vs None. During recovery both None and Round 4 fetched all of flow.py after reading assess. Round 3 supplied the definition and avoided tool calls. Recovery accounted for 80.5% of Round 4 tokens.

等长变更测试中，rates.py 内容变化但大小与修改时间不变。第四轮按内容版本重新读取它，复用 policy.py。模型两次都索取了两个定义。磁盘缓存命中不等于模型输入减少。三组均给出正确的新金额 [83,187]。

The changed source retained its size and timestamp. Round 4 refreshed rates.py and reused policy.py locally, but the model requested both definitions again. A local cache hit does not imply reduced model input. All arms returned [83,187].

升级判据审计：去重后的名称数 k 永远小于或等于原数量 n，因此 k < n 与 k != n 在这里等价。三组首轮都选了 <。参考语法树要求 !=，所以严格评分均失败。第二轮无包和第四轮仍选 <，真值表正确但参考操作符不符。第三轮明确要求任意不一致均拒绝后全部选 !=。没有追改第三轮历史成绩，也不能推断当时失败原因。

Upgrade grader audit: distinct names cannot outnumber inputs. Both < and != are behaviorally valid here. All arms chose < initially, missing the strict AST target. None and Round 4 retained < on the truth-table turn. All delivered != on the final explicit consistency request. No historical outcome was reclassified.

每组四个任务，每题一次，按组轮换。无包、第三轮 --prepare、第四轮 Workspace 共享同一只读工具、任务及评分。CLI 使用本机隔离临时会话，逐条核对 instructionSources 为空。gpt-6.3-astra，默认速度，逐轮请求 low。24 次用户轮请求、13 次读文件工具调用。工具往返可能触发额外推理，接口没有提供独立计费请求数。无附加复跑。

Four matched tasks per arm, one trial each. Isolated ephemeral local Codex sessions with empty instruction sources, gpt-6.3-astra, default tier and low requested each turn. 24 user turns and 13 file-tool calls. Additional inference may follow tool calls. The exact backend request count was not exposed.

总量按累计用量逐轮相减，缓存属于输入。计时包含上下文准备、模型等待、工具往返和判分，不含建会话、准备文件及计算版本。重复项按同一路径、符号和内容版本重复提供计数，整文件与定义视为不同项。失败轮数与最终通过分列，内部返工无法观测。未保存原会话。回答字段已脱敏，部分代码中的冒号与换行转义也被过滤，升级补丁可直接核查。

Usage deltas include cached input once. Time includes context preparation, tools, model and grading, excluding session startup, fixture preparation and content version generation. Duplicate items require an identical reference and file version. Whole files and definitions are distinct. Internal revisions are unknown. Sanitization also masked some escaped code fragments. Upgrade patches remain readable.

严格通过要求每轮都有当前版本证据、正确回答及适用的参考 AST 和回归检查。最终通过只看末轮。只对可信参考源码运行回归。每题单次、任务长度不同，合计与均值均不代表显著性。当前验证是可选宿主集成，不验证桌面自动触发。建议保留现有安装，第四轮仅供验收。

Strict success requires every turn to meet evidence, answer and applicable reference AST and regression requirements. Final success checks only the last turn. Regression code runs on the trusted reference. Optional integration was tested, not desktop auto-discovery. Keep the existing installation pending review.
