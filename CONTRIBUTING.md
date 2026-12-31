# 贡献指南 / Contributing

## 中文

欢迎提交问题、改进建议与 Pull Request。先确定交付目标、影响范围和最小可验证的变更；一个 PR 尽量对应一个独立问题。

- 在 Issues 中描述实际目标、宿主、版本或提交 SHA、预期与实际结果；提供最小脱敏复现。
- 新增或修改规则时，核对路由索引、注册表、相关工作流和同类规则，避免重复入口。新增需要打包的文件须显式加入 `tools/files.txt`，保持排序和去重。
- 修改代码或规则前先确认必要的验收用例。运行 `python -B -m unittest discover -s tests -v` 和 `python -B flow.py check`；Windows 环境允许执行脚本时运行 `powershell -File tests/windows.ps1`。
- 新增上游内容必须注明作者、来源、版本或提交、许可证及变更范围；保留相应版权和许可全文。不要提交无明确再分发许可的内容。
- 不公开密码、API Key、定位、私人邮箱、绝对本地路径或真实用户数据。安全问题按 [SECURITY.md](SECURITY.md) 处理。
- PR 说明包括变更原因、范围、验收证据与未验证项；不要用示例或测试数量代替真实运行结果。合并与发布分别验收。

## English

Issues, suggestions, and pull requests are welcome. Define the outcome, affected scope and smallest verifiable change; keep each PR focused on one independent issue.

- Describe the goal, host, version or commit SHA, expected behavior and actual behavior; provide a minimal sanitized example.
- For rule changes, check the routing index, registries, related workflows and overlapping rules. Add distributable files explicitly to the sorted, duplicate-free `tools/files.txt` manifest.
- Define acceptance checks before changing code or rules. Run `python -B -m unittest discover -s tests -v` and `python -B flow.py check`. Run `powershell -File tests/windows.ps1` where local policy permits.
- Attribute new upstream material with author, source, version or commit, license and adaptations. Preserve copyright and complete applicable license text; do not contribute material without clear redistribution rights.
- Never publish credentials, personal location, private email, absolute local paths or real user data. Handle security problems as described in [SECURITY.md](SECURITY.md).
- A PR should explain its intent, scope, actual verification and outstanding checks. Samples and test counts alone do not prove real host behavior. Review and release are distinct steps.
