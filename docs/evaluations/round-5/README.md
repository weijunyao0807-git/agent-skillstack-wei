# agent-skillstack-wei · 第五轮 / Round 5

[HTML](report.html) · [CSV](trajectories.csv) · [Turns](runs.jsonl) · [Protocol](protocol.json)

三组均为 4/4 条轨迹、8/8 轮通过。第五轮平均比无包少用 47.02% Token，但耗时增加 13.57%。只有打包与安装一题同时降低了用量和时间。第三轮修正版平均比第五轮少用 Token，速度也更快。

All three groups passed four two-turn tasks each. Round 5 averaged 47.02% fewer total tokens but took 13.57% longer than None. Only the packaging and installation task improved both. Round 3 had lower mean token usage and time than Round 5.

组别 | 完整通过 | 失败轮 | 输入 | 其中缓存 | 输出 | 总 Token | 耗时 s | 工具 | 本地读取 | 全文 | 重复项 | 重叠行 | 发送行
--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---
无包 | 4/4 | 0 | 30,767 | 13,427 | 523 | 31,290 | 37.35 | 9 | 18 | 1 | 0 | 87 | 541
第三轮修正 | 4/4 | 0 | 14,466 | 2,353 | 460 | 14,926 | 39.549 | 7 | 22 | 0 | 4 | 129 | 224
第五轮 | 4/4 | 0 | 16,080 | 3,293 | 499 | 16,579 | 42.418 | 9 | 10 | 0 | 0 | 79 | 174

每题平均 | 无包 T | 第三轮 T | 第五轮 T | Δ 无包 | Δ 第三轮 | 无包 s | 第三轮 s | 第五轮 s | Δ 无包 | Δ 第三轮
--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---
平均 | 7,822.5 | 3,731.5 | 4,144.75 | -3,677.75 / -47.02% | +413.25 / +11.07% | 9.338 | 9.887 | 10.604 | +1.27 / +13.57% | +0.72 / +7.26%
打包与安装 | 3,586 | 2,238 | 2,210 | -1,376.00 / -38.37% | -28.00 / -1.25% | 8.306 | 6.859 | 6.378 | -1.93 / -23.21% | -0.48 / -7.01%
验收与退出码 | 3,408 | 4,715 | 5,860 | +2,452.00 / +71.95% | +1,145.00 / +24.28% | 9.332 | 9.979 | 11.438 | +2.11 / +22.57% | +1.46 / +14.62%
未指定符号 | 21,347 | 4,153 | 3,644 | -17,703.00 / -82.93% | -509.00 / -12.26% | 10.645 | 11.725 | 10.687 | +0.04 / +0.39% | -1.04 / -8.85%
规则链接迁移 | 2,949 | 3,820 | 4,865 | +1,916.00 / +64.97% | +1,045.00 / +27.36% | 9.067 | 10.986 | 13.915 | +4.85 / +53.47% | +2.93 / +26.66%

无包组在“未指定符号”任务读取整份 flow.py，单题消耗 21,347 Token。事后去掉该题，其他三题无包共 9,943，第五轮共 12,935，第五轮反而多用 30.09%。这项敏感性分析不改变正式统计。缓存属于输入，不能把总 Token 差当费用差。

One full flow.py read contributed to the 21,347-token None task. Excluding that pair as a sensitivity check, the other three tasks cost 9,943 tokens for None and 12,935 for Round 5 (+30.09%). The main totals retain all observations. Cached input is counted once. Token totals are not fees.

第五轮保留第三轮的显式定义提取，采用第四轮按版本复用的思路，并支持常量、行段与长文件索引。实测中第三轮和第五轮均未回传全文。第五轮本地读取从第三轮的 22 次减少到 10 次，严格重复项由 4 降为 0，但文件工具从 7 次升到 9 次。验收和链接两题在收到已读提示后继续请求索引和行段，行段共重传 42 行。这解释了为什么仅靠去重无法保证提速。

The candidate combines explicit extraction with version-aware caching, constants, line ranges and a large-file index. Neither skill arm sent an entire file. Local reads fell from 22 to 10 and duplicate items from 4 to 0 versus Round 3. Tool calls rose from 7 to 9. In two tasks the model requested an index and ranges after a reuse notice, resending 42 lines.

测试使用第三轮真实源码的隔离副本和新注入的故障。打包题先修入口名，再处理成员排序；验收题模拟等长配置变更；未指定符号题先分析英文边界、否定逻辑，再修复数字边界回归；链接题对比原生包收录范围与链接改写。每轮必须使用当前版本证据。输出按实际函数结果评分。补丁须唯一匹配、语法树等于可信实现，随后运行参考源码的正反回归；等效但不同的实现也可能被拒绝。

Isolated copies of the Round 3 repository were used with newly seeded faults. Tasks covered ZIP compatibility, changed exit codes, keyword boundaries and native links. Outputs were checked against real functions. Edits required unique replacement and reference AST equality before running trusted positive and negative tests. Alternative equivalent edits can fail this strict rule.

本机 Codex 隔离临时会话，逐条确认 instructionSources 为空。模型 gpt-6.3-astra，默认档，逐轮请求 low。每组 4 题各一次，交错顺序。同一读取工具接口，无包不附技能，第三轮调用 --prepare 对应函数，第五轮使用 Focus 宿主接口。原生文字安装不自动启用辅助工具，桌面自然触发未验证。每题没有重复采样，不能据此推断稳定收益或质量等效。

Local ephemeral Codex sessions verified empty instruction sources. The model was gpt-6.3-astra with default tier and low requested per turn. Each arm saw each task once in interleaved order. Round 3 used prepare, Round 5 used the Focus host API. Native text installation alone does not activate preprocessing. Desktop discovery was not tested. These are descriptive results.

时间包含上下文准备、模型等待、读取和评分，不含启动、创建副本及版本生成。工具按批计；本地读取按宿主读取源码次数计，不含判分器。严格重复项指同一路径、同版本、同选择器再次发送。重叠行按任务内相同路径、行号与内容的非空代码行复算，跨版本也计，包含必要复验，索引不算源码。工具命令与内部返工未做费用推断。CSV、JSONL 和协议均可离线核对。

Wall time includes context preparation, model, reads and grading but excludes startup, fixture setup and version generation. Tool calls count batches. Local source reads exclude grading. Duplicate items match path, version and selector. Overlap replays nonblank source lines by path, line number and text across versions, excluding indexes and including legitimate checks. Internal revisions are unknown.
