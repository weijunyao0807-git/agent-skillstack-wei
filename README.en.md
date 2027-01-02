# agent-skillstack-wei · General-purpose AI engineering skill stack

[简体中文](README.md)

An independent, open-source collection of engineering guidance for AI-assisted development. Use it for multi-step design, debugging, refactoring and verification. Simple questions, chat, status checks and trivial changes do not need to load the stack. Select one primary rule card or workflow per task and reuse context rather than repeatedly loading it.

## Get started

**Current public installer: [R3 fixed research pre-release](https://github.com/weijunyao0807-git/agent-skillstack-wei/releases/tag/r3-fixed-2027.01.02).** It is not a verified stable release and does not replace existing installations automatically. Source code, releases and evaluation data are freely available.

- [Executable installer/source ZIP](https://github.com/weijunyao0807-git/agent-skillstack-wei/releases/download/r3-fixed-2027.01.02/agent-skillstack-wei.zip)
- [Native single-skill folder ZIP](https://github.com/weijunyao0807-git/agent-skillstack-wei/releases/download/r3-fixed-2027.01.02/agent-skillstack-wei-native.zip)
- [SHA-256 checksums](https://github.com/weijunyao0807-git/agent-skillstack-wei/releases/download/r3-fixed-2027.01.02/SHA256SUMS.txt)

Verify the downloaded checksum (Windows PowerShell: `Get-FileHash .\agent-skillstack-wei.zip -Algorithm SHA256`). GitHub's generic generated Source code ZIP is not the executable installer. With Python 3.10+, inspect trusted installer options first and install only if desired:

```sh
python -IBS agent-skillstack-wei.zip --help
python -IBS agent-skillstack-wei.zip
```

The offline installer targets the current user's Codex skill directory and recognizes `CODEX_HOME`. It skips identical content, updates recognized unmodified older versions, preserves custom content, and does not change global instructions. To select another compatible skill directory, use `--skills-dir`. Whether the host discovers or automatically selects the entry is host-dependent; restart or start a new session if necessary.

## What's included

The following describes the repository's core text rule stack; for the actual R3 fixed installed version, consult its release asset and bundled documentation.

- 36 standalone rule cards across navigation, requirements, understanding, design, collaboration, engineering, verification and communication.
- 22 complete workflows, including investigation, fixes, features, refactoring, performance, review, handoff, release and safe pause.
- 24 engineering principles with self-check questions.
- Five text adapters for Codex, Claude, Cursor, DSH and generic assistants; these are not all native plugin integrations.
- Optional Python standard-library command-line helper for inspecting rules, drafting prompts and preparing acceptance checklists. The helper does not contact external services, launch subprocesses or modify the target project.

See the [routing index](ROUTES.md), [engineering principles](principles/README.md), and [task contract](docs/CONTRACT.md). Core rules and examples currently use Simplified Chinese; the repository overview and maintenance documents are bilingual.

## Choose one entry

| Need | Entry | Outcome |
| --- | --- | --- |
| Clarify assumptions | [Interrogate](skills/requirements/interrogate/SKILL.md) | Terms, counterexamples, decisions |
| Clarify acceptance | [Sharpen](skills/requirements/sharpen/SKILL.md) | Minimal specification and non-goals |
| Split a large task | [Phases](workflows/phases.md) | Dependencies, demonstrable steps and blockers |
| Improve boundaries | [Refactor](workflows/refactor.md) | Comparison of old and new behavior |
| Review changes | [Parallel review](workflows/parallel-review.md) | Separate specification and quality checks |
| Prevent rework | [Reflect](skills/collaboration/reflect/SKILL.md) | Improvement and regression examples |

In Codex, the single entry is [SKILL.md](SKILL.md). In another agent, IDE or chat interface, copy [START.md](START.md) into the task or use the selected card directly. The [adapters](adapters/README.md) are text prompts, not native integration claims.

Optional local commands:

```sh
python -B flow.py check
python -B flow.py list skills
python -B flow.py show tdd
python -B flow.py plan "Fix duplicate save behavior" --assistant codex
python -B flow.py skill tdd "Design a failing test for duplicate saves" --format json
```

Use `--flow` to select a workflow explicitly, `--format json` for structured output. Capability declarations do not authorize or invoke tools; user-reported observations are not independent verification.

## Compatibility and verification

| Host / mode | Support scope |
| --- | --- |
| Codex | Single native skill entry; actual discovery and behavior must be checked in the target host |
| Other assistants / IDEs | Text adapters or directly supplied rule cards; no claim of native plugin compatibility |
| Python helper | Python 3.10+; standard library, local execution |
| Windows | PowerShell smoke-test script included; run where local execution policy permits |

To reproduce R3 fixed, use a clean source-only checkout of the [pinned commit a0285e09](https://github.com/weijunyao0807-git/agent-skillstack-wei/tree/a0285e09bb75c7e3c95534682e43ff197cb1fabf), rather than main with its appended evaluation archive. Development candidates, evaluation archives and release assets are distinct. Build native content with `python -B tools/package.py codex` to `dist/agent-skillstack-wei/`. This converts nested skill files into rule files so the host sees one root SKILL.md. Do not copy the entire source tree into a native skill directory. See [release checklist](https://github.com/weijunyao0807-git/agent-skillstack-wei/blob/main/docs/RELEASING.md) for tests, checksums, and release gates. [The seven-round evaluation archive](docs/evaluations/README.md) provides captured results, per-round protocols, sensitivity analyses and counterexamples. R3 fixed is a selected research candidate, not a proven optimum. Some R3 fixed experiments explicitly enabled local preprocessing; a stock text-only skill does not invoke that script automatically. Results are not universal token savings, cost reductions or success-rate guarantees.

## License and attribution

Project-authored licensable material is under [MIT](LICENSE.md), which permits use, modification and distribution subject to retaining copyright and license notices. Full copyright and license notices appear in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

- Lauren Tan (@poteto): [pstack capability list](https://github.com/cursor/plugins/tree/aa9d1dfec8a1e0a24e6cd71fb4f85d8ce66e75cb/pstack), fixed snapshot.
- Matt Pocock: [skills](https://github.com/mattpocock/skills), with a [method crosswalk](docs/METHODS.md).

This independent adaptation acknowledges upstream concepts and identifiers; it is not an official plugin or endorsement by upstream authors, Cursor, or OpenAI. The notices accompany generated source and native packages.

## Contribute and maintain

[Contribution guide](https://github.com/weijunyao0807-git/agent-skillstack-wei/blob/main/CONTRIBUTING.md) · [Security reporting](https://github.com/weijunyao0807-git/agent-skillstack-wei/blob/main/SECURITY.md) · [Changelog](https://github.com/weijunyao0807-git/agent-skillstack-wei/blob/main/CHANGELOG.md) · [Release checklist](https://github.com/weijunyao0807-git/agent-skillstack-wei/blob/main/docs/RELEASING.md). Please use sanitized examples and do not upload secrets, user data or proprietary source.
