# Round 7 — fixed candidate evaluation / 第七轮定版评测

**Research only / 研究结果，非正式版本发布.** R7 uses an explicit opt-in host evidence broker, not native automatic evidence reuse. The candidate did not meet the combined savings target and has not been promoted or installed. / R7 依赖宿主主动接入的证据复用机制；原生文本技能不会自动支持。它未达到综合节省目标，未晋升或安装。

| Metric / 指标 | No skill / 无技能包 | R7 | Change / 变化 |
|---|---:|---:|---:|
| Total tokens / 总 Token | 33,405 | 35,278 | +5.61% |
| Mean elapsed seconds / 平均耗时秒 | 8.8524 | 8.5335 | -3.60% |
| Reads / 文件读取 | 42 | 28 | -33.33% |
| Repeated reads / 重复读取 | 20 | 6 | -70.00% |
| Passed trajectories / 通过轨迹 | 12/12 | 12/12 | unchanged |

Six tasks, two repetitions per arm, 12 matched pairs, 24 trajectories, 48 user-model turns; standard tier, low effort, GPT-6.3 Astra; 49 offline tests passed. No pair saved tokens. These observations are not billing statistics, model training, or a general guarantee of speed or efficiency. Raw answers were omitted and cannot be retrospectively regraded. / 六类任务、每组两次重复、12 对配对、24 条轨迹、48 个用户轮次；标准模式、低推理强度、GPT-6.3 Astra；49 项离线测试通过。没有一对实测减少 Token。这些数据不是额度计费、模型训练或普遍提速承诺。原回答未保留，无法事后重新评分。

- [Bilingual PDF / 双语 PDF](report.pdf) · [HTML](report.html)
- [Frozen protocol / 冻结协议](FINAL-PROTOCOL.md) · [protocol.json](protocol.json)
- [Raw metrics / 原始计量](runs.jsonl) · [analysis.json](analysis.json) · [summary.csv](summary.csv) · [trajectories.csv](trajectories.csv)
- [Reproduction evidence archive / 实验复核包](agent-skillstack-wei-R7-review.zip): includes frozen experimental source, MIT attribution, grading and offline analysis code, checks, and per-file SHA-256 manifest. It is not an installable release. / 包含冻结实验源码、MIT 署名、判分与离线分析脚本、检查和逐文件 SHA-256 清单；不是正式安装包。

Archive SHA-256: `a1ad9a40b329b8233529a83a5afda60a0f216116245f390fdd0407e48f849f00`.

Raw metrics SHA-256: `befcece6d87d36c9472e1e2b34d405f87a14e692ab5d1984c3b0c01673f8f4c8`.
