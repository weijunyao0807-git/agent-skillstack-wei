# 更新记录 / Changelog

这里记录可核对的源码变化，**不代表已经创建或发布 GitHub Release**。  
This log records source changes; it does **not** imply a GitHub Release has been published.

## 未发布 / Unreleased

- 将公开 R3 fixed 预发布附件、校验文件与实验归档连至双语入口，增加脱敏反馈模板。 / Linked the public R3 fixed pre-release, checksums and evaluation archive from both readmes and added a sanitized feedback template.

本次仅更新仓库文档，不替换已发布 R3 文件。 / This changes repository documentation only; it does not replace published R3 assets.

## 2027-01-02 — R3 fixed 研究预发布 / Research pre-release

[发行记录 / Release notes](https://github.com/weijunyao0807-git/agent-skillstack-wei/releases/tag/r3-fixed-2027.01.02) · [评测归档 / Evaluation archive](docs/evaluations/README.md)

- 保留原始 R3 fixed 测试版，公开安装 ZIP、原生 ZIP 和校验文件。 / Preserved the tested R3 fixed payload and published installer ZIP, native ZIP and checksums.
- 发行记录报告干净源码目录 40 项自动测试通过；未完整验证所有宿主或原生桌面启动。 / The release record reports 40 automated tests passed in a clean source-only checkout; full cross-host and native desktop discovery/invocation were not verified.
- 研究候选需要按协议解释（见各轮数据），不代表普遍省 Token 或稳定版本。 / This research candidate must be interpreted under its evaluation protocols, not as universal savings or a stable release.

## 2026-12-31 — 仓库文档 / Repository documentation

- 补齐双语项目说明、贡献指南、安全报告说明、验证与发行清单。 / Added bilingual repository overview, contribution guidance, security-reporting guidance and release verification checklist.
- 现有能力、运行入口、安装器与应用版本均不因本次文档更新而改变。 / No changes to existing capabilities, runtime entry point, installer or application version from this documentation update.

## 2026-12-31 — 许可和归属 / Licensing and attribution

Source commit: [d522a5a](https://github.com/weijunyao0807-git/agent-skillstack-wei/commit/d522a5a6a6b1f66edff6a2208e9bf172bb9d534a)

- 增加自身可授权内容的 MIT 许可与 Lauren Tan、Matt Pocock 的完整上游许可声明。 / Added the MIT license for project-authored licensable material and full upstream notices for Lauren Tan and Matt Pocock.
- 更新打包清单，将许可同步到源码包与原生安装包；兼容已识别且未修改的历史安装。 / Updated packaging to include notices in source and native builds and recognize supported unmodified earlier installations.
- 上游方法、名称与本项目适配内容的关系见方法对照。 / Consult the method crosswalk for the relationship between upstream methods, identifiers and project adaptations.
