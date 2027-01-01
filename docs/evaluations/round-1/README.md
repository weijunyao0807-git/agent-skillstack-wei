# agent-skillstack-wei

三组各 6/6 通过。新版平均总 Token 比原版多 17.83，比无包多 927.17。新版平均耗时最低，原版一次轻量请求耗时 12.595 秒，拉高了均值。All groups passed 6/6. New used more tokens and had the lowest observed mean latency. One slow baseline run materially affects the comparison.

[HTML](report.html) · [JSON](runs.json)

Task | Tokens None / Base / New | New − Base | New − None | Seconds None / Base / New | New − Base | New − None
---|---|---|---|---|---|---
轻量 · Concept | 10,463.667 / 10,489.667 / 10,489.667 | +0.000 / +0.00% | +26.000 / +0.25% | 5.233 / 7.767 / 5.101 | -2.665 / -34.32% | -0.132 / -2.52%
复杂 · Refund diagnosis | 10,657.667 / 12,450.333 / 12,486 | +35.667 / +0.29% | +1,828.333 / +17.16% | 5.711 / 6.37 / 5.301 | -1.069 / -16.78% | -0.410 / -7.18%
合计 · Equal mix | 10,560.667 / 11,470 / 11,487.833 | +17.833 / +0.16% | +927.167 / +8.78% | 5.472 / 7.068 / 5.201 | -1.867 / -26.41% | -0.271 / -4.95%

2026-12-31 · Windows · Codex CLI 0.180.0-alpha.5.1 · ephemeral · low effort · default model and tier. 同一 CLI 默认模型与速度档，未获取后端实际模型和档位。每题三轮，轮换组序，独立目录，禁用联网搜索、记忆、插件及子代理。只保留合成样本和计数。原版为 004b513，新版为本地候选。None 组指示跳过技能包。轻量组的启用说明比无包组长。复杂任务随附对应 START.md，未测原生自动发现。

Same CLI defaults throughout. Effective backend model and tier unconfirmed. Three rotated rounds per task, separate working directories, no web search, memories, plugins or subagents. None was instructed to skip the package. The light prompt includes a longer instruction for both package arms. Complex runs embed the matching START.md. Native discovery was not tested.

轻量题判断重构是否保留外部行为，仅 YES 通过。复杂题定位退款错减，逐项检查 JSON、行号 6、修复前 [68,30]、修复后 [82,46]、替换语句 balance += amount。金额为正，初始 100 扣 25 退 7，初始 50 退 5 扣 12 退 3。仅两道固定题，均首次通过，无法据此推断复杂工程质量或稳定加速。

Light requires exactly YES for behavior-preserving refactoring. Complex checks the exact JSON keys and values for line 6, old [68,30], new [82,46] and fix balance += amount with normalized whitespace. Cases start at 100 with charge 25 and refund 7, then 50 with refund 5, charge 12 and refund 3. Two tasks cannot establish general quality or speed gains.

CLI JSON usage。总量 = input_tokens + output_tokens，缓存属于输入。耗时为本地进程启动到退出，含服务等待。两题禁用工具，正式组命令、重复命令和重复读取均为 0，不能评价文件复用。首次验收后需要重做的次数为 0，模型内部返工未知。¹ 试跑 Read / Repeat 统计命令中的文件名及同次重复尝试，不代表读取成功。— 表示未测或不适用。

CLI JSON usage includes cached tokens within input. Total = input + output. Wall time includes startup and service wait. Formal tasks prohibited tools. Zero commands and repeated reads cannot establish reuse. No post-grading redo was needed. Internal revisions are unavailable. ¹ Pilot reads count filename attempts, duplicates within a run included. Dashes mean unavailable or inapplicable.

另列首次文件模式试跑三次与一次新版诊断。命令均失败，诊断报告应用运行服务不可用，未获得可验收答案，未混入正式统计。未保存会话、命令文本或账号数据。

Three initial file-based pilots and one New diagnostic are separate. Commands failed and the diagnostic reported unavailable app runtime provisioning. These blocked attempts are excluded from formal aggregates. No transcripts, command strings or account data are included.
