# Round 6 Engineering Evaluation / 第六轮工程评测

2026-12-31 · Experimental results only / 仅发布实验结果

- [Bilingual report (PDF) / 双语报告（PDF）](report.pdf)
- [Offline HTML report / 离线 HTML 报告](report.html)
- [Protocol / 评测协议](protocol.json) · [Plan / 方案](plan.md)
- [Statistics / 统计](stats.csv) · [Matched trajectories / 匹配任务](trajectories.csv) · [Turns / 逐轮数据](turns.csv) · [Raw records / 原始记录](runs.jsonl) · [Earlier rounds / 历次汇总](history.csv)

Four matched tasks, four configurations, 16 independent trajectories and 28 user turns. All four arms passed their four controlled tasks. R6 averaged 3,995.25 tokens and 6.67 seconds per task: 5.30% fewer total tokens and 9.78% less mean time than the installed snapshot, but 40.70% more total tokens and 10.89% less mean time than no skill pack. Each cell has one observation. No general performance or quality-equivalence claim is warranted.

四种配置、四个匹配任务，16 条独立轨迹、28 次用户交互。每组四题均通过。R6 平均 3,995.25 Token、6.67 秒，相对安装快照平均 Token 减少 5.30%、平均耗时减少 9.78%，但相对无技能包平均 Token 增加 40.70%、平均耗时减少 10.89%。每个对照格只有一次观测，不据此承诺普遍节省额度或质量等效。

The R6 candidate is not promoted to the default skill or distributed here. The experiment is not model training, and token counts are not fees or account-quota percentages. History rows use different workloads and are not pooled. The protocol records source fingerprints for reproducibility; earlier source paths refer to separately retained local evidence, not files published in this directory.

本次不将 R6 候选升级为默认版本，也不在本目录发布候选安装包。该实验并非模型训练，Token 数不等于费用或账户额度；历次任务不同，不合并均值。协议记录来源指纹，历史路径指向另行保留的本地证据，并非本目录的公开文件。

Repository [MIT license](../../../LICENSE.md) and [third-party notices](../../../THIRD_PARTY_NOTICES.md) apply; no change to those notices. / 保留仓库 MIT 许可和第三方署名。
