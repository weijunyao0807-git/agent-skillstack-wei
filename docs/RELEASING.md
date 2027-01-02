# 发行与验证清单 / Release and verification checklist

## 中文

当前公开版本为 [R3 fixed 研究预发布版](https://github.com/weijunyao0807-git/agent-skillstack-wei/releases/tag/r3-fixed-2027.01.02)；它不是正式稳定版。[评测归档](evaluations/README.md) 与发布附件分开保存。复现该版本应使用固定源码提交及干净源码目录，含评测归档的 main 不作为可构建发行源码。普通 GitHub 自动生成的 Source code ZIP 不能代替可执行安装包。以下是今后发布的门槛，不是已执行的检查。

1. 固定待发布提交和版本，核对更新记录、许可、归属、支持平台与已知限制。先确保源码工作树清洁、没有私密信息。
2. 在干净的本地源码目录运行：
   ```sh
   python -B flow.py check
   python -B -m unittest discover -s tests -v
   python -B tools/package.py zip
   python -B tools/package.py codex
   ```
   Windows 环境允许时另运行 `powershell -File tests/windows.ps1`。旧构建输出不相同会被保留，使用新的清洁目录构建，不强行覆盖。
3. 核对 `agent-skillstack-wei.zip` 文件及 `dist/agent-skillstack-wei/` 原生目录；打包内容只来自明确清单。确认两个许可文件存在、原生目录只有根部 SKILL.md、规则链接完整。
4. 在获准的临时本地技能目录实际安装，检查首次安装、重复安装、受支持旧版升级和自定义内容保护；测试完成后仅清理自己的临时目录。不修改正常用户的安装。
5. 在目标宿主实际开启新会话，检查是否发现入口、显式/自动调用是否符合规则、简单问题是否无需加载。其他宿主仅验证其实际支持的文字模式，不能从文档推断原生兼容。
6. 生成待上传 ZIP 的 SHA-256（Windows: `Get-FileHash .\agent-skillstack-wei.zip -Algorithm SHA256`；Linux: `sha256sum agent-skillstack-wei.zip`；macOS: `shasum -a 256 agent-skillstack-wei.zip`），写入单独的校验文件。仅记录实际计算值。
7. 整理中英文发行说明，注明版本/提交、变更、兼容性、安装步骤、校验值、已知限制、未运行项和许可证。没有可复现验证就不声称节省了多少 token 或提高了多少成功率。
8. 获得发布许可后再创建对应 tag、GitHub Release 并上传实际安装 ZIP 和校验文件；回读公开页面并核对下载文件、哈希和目标提交。未通过的必需项阻止正式发布。

### 发行说明模板 / Release notes template

- 版本 / Version:
- 源码提交 / Source commit:
- 状态 / Status (draft, prerelease, released):
- 变更 / Changes:
- 安装与支持范围 / Installation and support:
- 验收证据 / Verification evidence:
- 未运行、受阻与已知限制 / Not run, blockers and known limitations:
- 下载附件与 SHA-256 / Assets and SHA-256:
- 许可及归属 / License and attribution:

## English

The current public version is the [R3 fixed research pre-release](https://github.com/weijunyao0807-git/agent-skillstack-wei/releases/tag/r3-fixed-2027.01.02), not a stable release. The [evaluation archive](evaluations/README.md) is kept separately from release payloads. Reproduce a pinned release in a clean source-only checkout, not main with appended evaluation reports. The automatically generated GitHub source ZIP is not the executable installer. This checklist defines future release gates; it does not claim they have already been executed.

1. Pin the release commit and version; review the changelog, license, attribution, compatibility and known limitations. Use a clean source checkout with no sensitive information.
2. Run the four commands above in a clean local checkout. Run the Windows smoke-test script when its execution is permitted. Use a clean directory if different previous output exists; never force an overwrite.
3. Inspect the actual source ZIP and native build directory; confirm both license files, the single root SKILL.md in the native package, and valid rule links.
4. Install into an authorized temporary local skills directory and exercise first install, repeat install, supported upgrade and custom-content preservation. Clean only the temporary area created for the test.
5. Open a real new session in each target host: verify discovery and invocation behavior and ensure trivial tasks do not load the stack unnecessarily. Text adapters do not imply native plugin compatibility.
6. Compute the actual SHA-256 of the upload asset using the platform command above, and include a checksum file.
7. Write bilingual release notes using the template; distinguish passed, failed, blocked and not-run checks. Do not claim token savings or effectiveness without a reproducible measurement.
8. After explicit release authorization, create the version tag, GitHub Release and actual installer/checksum assets. Verify the public page, downloaded checksum and source commit. Failed or blocked mandatory checks prevent stable publication.

License: [MIT](../LICENSE.md). Upstream notices: [THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md). 
