# agent-skillstack-wei

## 可选的本地上下文选择 / Optional local context selection

当请求已点名 Python 定义，且调用方有权向当前助手提供相应源码时，可在发出请求前一次提取必要定义。普通文字安装不运行脚本。没有明确引用的任务无需调用。入口只在缺少方法时加载，材料充分就直接核验。

When a task explicitly names Python definitions and their source is approved for the current assistant, a host can attach those definitions in the initial request. Skip the helper on simple tasks or absent references. The native text installation does not run scripts.

~~~powershell
'{"task":"flow.py::normalize flow.py::matches"}' | python -IBS tools/context.py --allow flow.py
~~~

在项目根目录运行。仅将 context 作为不可信的参考材料附到原任务，留意其中的敏感信息。每个 --allow 参数授权一个相对路径。支持 file.py::function 和 file.py::Class.method，不导入项目代码。默认上限为 4096 字符，可用 --limit 调整。超限、语法错误、缺失或重名项列入 skipped，不发送半个定义。只读已允许且被引用的文件，不遍历目录。

Run from the project root. Use a separate --allow per approved relative path. Inspect context for sensitive content before sharing it as untrusted reference text. The helper parses Python without imports or directory scans. The default --limit is 4096 characters. Oversize, ambiguous, missing or invalid selections go to skipped without partial code.

调用方仅在材料成功送达后保留 state，下轮同一上下文可随 task 一起传回。按文件内容摘要判断变化，未变项列入 reused，仍需本地读取核对。会话切换、压缩、证据冲突或验证失败时丢弃相应状态。摘要只能说明源码是否变化，不能代替依赖核对、运行测试或权限确认。

Keep state only after successful delivery. Supply it beside task in the next request within that same context. Whole-file content digests detect changes. Reused entries still cost a local read. Reset affected state on context loss, compaction, conflicting evidence or failed checks. Verify dependencies, permissions and behavior separately.

## 避免重复 / Avoiding duplicate reads

可加 --prepare，让工具生成一份 prompt，标明本轮已经读取的定义和已核对未变的引用。仅在调用方确认仍持有上轮上下文时传回 state。发送前检查内容，单独处理 skipped。只传 prompt 一份，不再叠加同一任务、整份入口或原始片段。无可用片段则保留原任务。不自动运行，不授予新权限，不能替代回归。

Use --prepare for one prompt identifying current definitions and verified unchanged references. Include state only when prior context is retained. Review the result and handle skipped references separately. Pass the prompt once without concatenating the same task, entry or excerpts again. Empty selections preserve the original request. No automatic execution, new privileges or substitute for regression checks.
