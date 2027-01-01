# 离线对照评测 / Offline comparison

## 复现 / Replay

在含本地提交 004b513 的可信仓库根目录运行，使用全新的 build/replay 目录。只运行已核查的源码。两组都用当前脚本和同一份 tests/routes.json。没有 Git 历史时可直接传入两份本地源码和相应原生目录。

Run from a trusted checkout with local commit 004b513 and a fresh build/replay directory. The evaluator runs each checkout’s Python code. With no Git history, supply two trusted local source trees and matching native builds to the last two commands. Both runs use the same current script and fixtures.

~~~powershell
New-Item -ItemType Directory build/replay
git archive --format=zip 004b513 -o build/replay/base.zip
python -B -m zipfile -e build/replay/base.zip build/replay/base
python -B build/replay/base/tools/package.py codex
python -B -c "from pathlib import Path; import shutil; d=Path('build/replay/new'); [(p.parent.mkdir(parents=True, exist_ok=True), shutil.copyfile(n,p)) for n in Path('tools/files.txt').read_text().splitlines() for p in [d/n]]"
python -B build/replay/new/tools/package.py codex
python -B tools/evaluate.py build/replay/base build/replay/base/dist/agent-skillstack-wei > build/replay/base.json
python -B tools/evaluate.py build/replay/new build/replay/new/dist/agent-skillstack-wei > build/replay/new.json
~~~

## 判定与限制 / Interpretation

- 先看明确指定的流程或卡。单一轻量意图直接处理，CLI 返回 direct、空路径和空技能列表。其余优先暂停、开头的接手指令和明确限定的目标。每个候选只取最强触发词，按范围、长度、句首排序。调查和运行时诊断或追踪同分时取专项，其他并列或未知先调查。例子包括“什么是重构？”直接答、“只做复盘，涉及运行时诊断”选 reflect、“需要修复和重构”先调查。
- 同一任务保留目标、证据位置、版本和检查结果。工作树变更时仅检查相关差异，不能只看提交号。失败时复现反例，修正后重跑相关验收。接手时核对当前范围、环境及证据，旧许可不沿用。入口是文字规则，不在后台持久化用户上下文。
- Explicit selection wins. A simple standalone question such as “What is a deadlock?” returns direct with a null path and no skills. Otherwise prioritize pause, leading handoff requests and explicit scope. Rank each candidate’s strongest trigger by scope, length and leading position. Prefer runtime diagnosis or tracing over a tied generic investigation. Investigate unresolved ties or unknown tasks first.
- Reuse confirmed facts with source, version and check result. Inspect relevant local changes even at the same commit. Reproduce failures and rerun affected checks. On handoff verify scope, environment and evidence again. Permissions do not carry over. The text entry stores no user state.

| 30 条开发样本 / 30 development cases | 004b513 | 本次候选 / Candidate |
| --- | ---: | ---: |
| CLI 路由命中 / Exact route ID | 21/30 | 30/30 |
| CLI 包内读取 / Loader calls | 300 | 180 |
| CLI 单次调用内重复 / Repeats within invocation | 0 | 0 |
| 模拟原生读取 / Simulated native reads | 55 | 40 |
| 模拟同会话重读 / Simulated session rereads | 3 | 2 |
| 模拟新增字符 / Simulated characters loaded | 84814 | 54031 |

样本列为类别、任务、预期 ID、可选会话、可选事件。比较前核对样本哈希。CLI 统计每次 plan 的 read_bundled 调用，含注册表和模板。原生模拟按 CLI 结果读根入口，缺链接时查索引，再读一条规则。direct 跳过。两版共用相同缓存，按会话、路径、大小和修改时间复用。changed 模拟目标版本失效，lost 清空会话。重读包含必要复验。字符按换行归一后的 Unicode 码点计，不含用户输入和宿主提示。可选参数 --tokenizer 指向本地 tokenizer.json，需已安装 tokenizers。逐文件编码，不加特殊标记，未提供则留空。样本参与过调优，不能推断真实宿主表现或节省比例。

Columns are group, task, expected ID, optional session and event. Match sample hashes first. CLI counts read_bundled calls per plan, including registries and adapters. Native replay uses the CLI route, loads the root, index only for missing links, then one rule. Direct skips all three. Both versions share the same cache policy keyed by session, path, size and modification time. The changed event invalidates the target and lost clears session context. Repeats include necessary rechecks. Counts use Unicode code points after newline normalization, excluding host prompts and tasks. Optional --tokenizer takes a local tokenizer.json with tokenizers already installed. Estimates encode each file without special tokens and default to null. These tuning examples cannot establish host behavior or token savings.

## 实测记录 / Live records

每次执行一行，固定任务、版本、宿主和验收条件，交替运行两版。缺失填 null。成功率为通过数除以通过与失败总数，返工率为其中需要纠正后重做的任务占比，缺失返工记录单列。受阻、未运行单列。实际 token 仅从宿主用量记录采集，耗时从接收任务到交付，证据须脱敏。

Use one JSON line per run. Alternate versions with matched tasks, host settings and acceptance criteria. Record host-reported usage and elapsed milliseconds from request to delivery. Success is pass divided by pass plus fail. Rework is the fraction of completed cases requiring a corrective redo among those with known rework status. Report missing, blocked and not_run separately. Use sanitized evidence and null for unavailable fields.

~~~json
{"case":null,"revision":null,"host":null,"model":null,"run":null,"route":null,"reads":null,"repeats":null,"input_tokens":null,"output_tokens":null,"elapsed_ms":null,"status":"not_run","rework":null,"evidence":null}
~~~
