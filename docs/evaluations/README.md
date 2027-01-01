# 评测数据总览 / Evaluation archive

**结论 / Conclusion:** 第三轮修正版（R3 fixed）是暂选的研究候选，不是已证明最优的通用省 Token 产品。所有轮次按各自协议独立报告，不混合平均数。总计 172 条测试轨迹、322 次实际模型交互（不是模型训练；阻塞的试跑不计）。
R3 fixed is the selected research candidate, not a proven universal token-saving product. Compare arms within each protocol only; do not pool across rounds. The archive contains 172 trajectories and 322 actual model interactions, not model training.

| 轮次 / Round | 轨迹 / Trajectories | 交互 / Turns | 数据 / Data |
|---|---:|---:|---|
| 1 | 18 | 18 | [报告、逐次数据 / Report and runs](round-1/) |
| 2 | 45 | 45 | [报告、协议、逐次数据 / Report, protocol and runs](round-2/) |
| 3 | 45 | 135 | [主实验与独立复测 / Primary and follow-up](round-3/) |
| 4 | 12 | 24 | [报告与原始指标 / Report and metrics](round-4/) |
| 5 | 12 | 24 | [报告与原始指标 / Report and metrics](round-5/) |
| 6 | 16 | 28 | [报告与原始指标 / Report and metrics](round-6/) |
| 7 | 24 | 48 | [报告、协议、复核包 / Report, protocol and review archive](round-7/) |

## 为什么选择 R3 fixed / Why select R3 fixed

| 第五轮同题对照 / Round 5 matched tasks | 无包 / None | R3 fixed | R5 |
|---|---:|---:|---:|
| 每轨迹平均总 Token / Mean total tokens | 7,822.50 | 3,731.50 | 4,144.75 |
| 每轨迹平均耗时 (s) / Mean seconds | 9.3375 | 9.88715 | 10.604475 |
| 完整通过 / Fully passed | 4/4 | 4/4 | 4/4 |

R3 相比无包总 Token 低 52.30%，但耗时高 5.89%。对照只包含四个任务各一次，且无包组一个任务读取全文产生 21,347 Token。去除该配对后（仅敏感性分析，不替代正式结果），R3 共 10,773 Token，无包 9,943，R3 反而高 8.35%。第三轮独立复测 R3 比无包低 3.00% Token、耗时低 18.24%，但两组皆仅 2/3 完整通过；第六轮同题对照 R3 平均 4,202.25 Token、无包 2,839.50。不能推广为稳定节省率。第七轮研究候选重复读取减少 70%，总 Token 增加 5.61%，不晋升。

R3 used 52.30% fewer total tokens and took 5.89% longer in Round 5. Each arm saw four tasks once. One None trajectory consumed 21,347 tokens after requesting a full source file. Excluding that matched task as a sensitivity analysis (not the main result), R3 used 10,773 versus None 9,943 tokens (+8.35%). Round 3's follow-up observed −3.00% tokens and −18.24% time but both arms passed only 2/3 complete trajectories. In Round 6 R3 averaged 4,202.25 versus None 2,839.50 tokens. These are not stable savings estimates. R7 reduced repeated reads by 70% but increased total tokens by 5.61%; it is not promoted.

**宿主限制 / Host limitation:** R3 fixed 评测使用明确启用的本地 `tools/context.py --prepare` 辅助工具；普通原生文字安装不会自动执行脚本，不会自动更改模型、推理等级或费用。只有复杂任务才按需选流程。严禁将主实验 R3 native/附片段与 R3 fixed 混为一谈。
The R3 fixed configuration required explicitly enabled local host preprocessing, not stock native Codex text installation. It does not change model, effort or billing. No automatic host integration is implied.

原始数据保留已采集的记录，未补造未保存的模型回答、日志或数据。R1–R5 的报告和指标从本地评测归档复制（R2 README 相对链接调整）；SHA256SUMS.txt 用于核对公开文件。R6–R7 保留原有公开报告和数据。缓存输入包含于输入总量一次；Token 不等于账单或计划额度消耗。详细评分、时间范围和限制见每轮报告。
Captured records are preserved; unavailable model answers, logs and other data are not fabricated. R1–R5 reports and metrics are copied from the archived evaluations (R2's prior-round link is adjusted); SHA256SUMS.txt checks public file integrity. R6–R7 retain their existing reports and data. Cached input is counted once within input; total tokens do not equal billing or plan consumption. See the per-round protocols for scoring and timing limitations.
