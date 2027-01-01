"""Check the allowlisted source archive and the single-entry native build without writing."""
import importlib.util
from io import BytesIO
import os
from pathlib import Path, PurePosixPath
import posixpath
import re
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("package", ROOT / "tools/package.py")
PKG = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(PKG)


class Package(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.sources = PKG.source_files()
        cls.native = PKG.native_files(cls.sources)

    def test_manifest_matches_source_only(self):
        expected = {".gitattributes", ".gitignore", "AGENTS.md", "README.md",
                    "README.en.md", "CHANGELOG.md", "CONTRIBUTING.md", "SECURITY.md", "SKILL.md",
                    "START.md", "ROUTES.md", "flow.py", "LICENSE.md", "THIRD_PARTY_NOTICES.md"}
        for directory in ("adapters", "agents", "docs", "principles", "registry", "skills",
                          "tests", "tools", "workflows"):
            for f in (ROOT / directory).rglob("*"):
                if f.is_file() and f.suffix in {".md", ".py", ".json", ".yaml", ".ps1"}:
                    expected.add(f.relative_to(ROOT).as_posix())
        expected.add("tools/files.txt")
        self.assertEqual(set(self.sources), expected)

    def test_license_notices_in_all_distributions(self):
        for name in ("LICENSE.md", "THIRD_PARTY_NOTICES.md"):
            self.assertEqual(self.native[name], self.sources[name])
        notice = self.sources["THIRD_PARTY_NOTICES.md"]
        self.assertIn(b"Copyright (c) 2026 Lauren Tan", notice)
        self.assertIn(b"Copyright (c) 2026 Matt Pocock", notice)
        self.assertEqual(notice.count(b"The above copyright notice and this permission notice"), 2)
        self.assertIn(b"MIT License", self.sources["LICENSE.md"])

    def test_single_discovery_entry(self):
        self.assertEqual(PKG.NAME, "agent-skillstack-wei")
        self.assertEqual([name for name in self.native if
                          PurePosixPath(name).name.lower() == "skill.md"], ["SKILL.md"])
        self.assertIn(b"name: agent-skillstack-wei\n", self.native["SKILL.md"])
        self.assertEqual(sum(name.endswith("/rule.md") for name in self.native), 36)
        self.assertEqual(sum(name.startswith("workflows/") for name in self.native), 22)
        self.assertEqual(self.native["principles/README.md"].count(b"\n## "), 24)
        self.assertIn("agents/openai.yaml", self.native)
        self.assertFalse(any(name.endswith((".py", ".json", ".ps1")) for name in self.native))

    def test_project_identity(self):
        name = "agent-skillstack-wei"
        self.assertEqual(PKG.NAME, name)
        for page in ("README.md", "README.en.md", "START.md"):
            self.assertEqual(self.sources[page].decode().splitlines()[0], "# " + name)
        self.assertIn(f'display_name: "{name}"', self.native["agents/openai.yaml"].decode())
        self.assertIn("name: " + name, self.native["SKILL.md"].decode().splitlines())
        for path, data in self.sources.items():
            if path.endswith(".md") and path not in {"LICENSE.md", "THIRD_PARTY_NOTICES.md"}:
                with self.subTest(path=path):
                    self.assertNotRegex(data.decode().replace(name, ""), r"(?i)agent[\W_]*skill[\W_]*stack")

    def test_default_selection_in_installed_entry(self):
        meta = self.native["agents/openai.yaml"].decode("utf-8")
        self.assertIn("policy:\n  allow_implicit_invocation: true", meta)
        description = self.native["SKILL.md"].decode("utf-8").split("---")[1]
        for entry in [description, self.native["START.md"].decode("utf-8")] + [
            self.native["adapters/" + key + ".md"].decode("utf-8")
            for key in ("generic", "codex", "cursor", "claude", "dsh")
        ]:
            for term in ["多步骤", "设计、排查、重构或验证", "无需点名", "状态查询",
                         "单行小改", "简单安装确认", "直接处理", "不加载技能"]:
                self.assertIn(term, entry)
        for key in ("SKILL.md", "START.md", "adapters/dsh.md"):
            self.assertIn("最多一张卡或一条流程", self.native[key].decode("utf-8"))

    def test_zip_command_installs_once_and_preserves_edits(self):
        with TemporaryDirectory(dir=ROOT, prefix="安装 验收 ") as tmp:
            folder = Path(tmp)
            archive = folder / (PKG.NAME + ".zip")
            archive.write_bytes(PKG.archive(self.sources))
            home = folder / "本地助手"
            def run(*options):
                return subprocess.run([sys.executable, "-IBS", archive.name, *options],
                                      cwd=folder, env={**os.environ, "CODEX_HOME": str(home)},
                                      capture_output=True, encoding="utf-8", timeout=20)
            result = run()
            self.assertEqual(result.returncode, 0, result.stderr)
            dest = home / "skills" / PKG.NAME
            self.assertEqual({f.relative_to(dest).as_posix(): f.read_bytes()
                              for f in dest.rglob("*") if f.is_file()}, self.native)
            self.assertFalse((home / "AGENTS.md").exists())
            entry = dest / "SKILL.md"
            before = entry.stat().st_mtime_ns
            self.assertIn("已是当前版本", run().stdout)
            self.assertEqual(entry.stat().st_mtime_ns, before)
            entry.write_text("本地自定义", encoding="utf-8")
            self.assertNotEqual(run().returncode, 0)
            self.assertEqual(entry.read_text(encoding="utf-8"), "本地自定义")
            other = folder / "另一个助手"
            result = run("--skills-dir", str(other))
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual((other / PKG.NAME / "SKILL.md").read_bytes(), self.native["SKILL.md"])
            self.assertEqual(entry.read_text(encoding="utf-8"), "本地自定义")

    def test_license_only_upgrade_preserves_known_prior_bundle(self):
        sys.path.insert(0, str(ROOT / "tools"))
        try:
            import install
            prior = {k: v for k, v in self.native.items()
                     if k not in {"LICENSE.md", "THIRD_PARTY_NOTICES.md"}}
            # Simulate a known license-free build without freezing current Markdown.
            from unittest.mock import patch
            self.assertIn("4c2866da06066aa6928f04990afbb1c1eeb2cb2d65ee0f09b7e532a842d7eae9",
                          install.PREVIOUS)
            allow = patch.object(install, "PREVIOUS", install.PREVIOUS | {install.fingerprint(prior)})
            allow.start()
            self.addCleanup(allow.stop)
            with TemporaryDirectory(dir=ROOT) as tmp:
                folder = Path(tmp)
                dest = folder / PKG.NAME
                for name, raw in prior.items():
                    path = dest / name
                    path.parent.mkdir(parents=True, exist_ok=True)
                    path.write_bytes(raw)
                install.install(folder, self.native)
                self.assertEqual(install.snapshot(dest), self.native)
        finally:
            sys.path.remove(str(ROOT / "tools"))

    def test_native_links(self):
        for name, content in self.native.items():
            if not name.endswith(".md"):
                continue
            for link in re.findall(r"\]\(([^)]+)\)", content.decode("utf-8")):
                if link.startswith("https://"):
                    continue
                file, _, fragment = link.partition("#")
                target = posixpath.normpath(posixpath.join(posixpath.dirname(name), file)) if file else name
                self.assertIn(target, self.native, (name, link))
                if fragment:
                    self.assertIn(f'id="{fragment}"'.encode(), self.native[target])

    def test_method_coverage_stays_out_of_the_default_context(self):
        table = self.sources["docs/METHODS.md"].decode("utf-8")
        rows = re.findall(r"^\| \x60([a-z-]+)\x60 \| \[.+?\]\(\.\./(.+?)\) \|", table, re.M)
        expected = """setup-matt-pocock-skills ask-matt grill-with-docs to-spec to-tickets
            implement code-review retro wayfinder prototype research improve-codebase-architecture
            diagnosing-bugs triage wizard implement-spec grill-me handoff to-questionnaire teach
            wait-what writing-for-agents pr codebase-design domain-modeling grilling tdd""".split()
        self.assertCountEqual([key for key, _ in rows], expected)
        self.assertLess(len({path for _, path in rows}), len(expected))
        for _, path in rows:
            self.assertIn(path, self.sources)
            self.assertIn(path.replace("/SKILL.md", "/rule.md"), self.native)
        self.assertNotIn("docs/METHODS.md", self.native)
        self.assertNotIn(b"METHODS.md", self.native["SKILL.md"])
        for name in ("phases", "parallel-review", "refactor"):
            self.assertIn(("workflows/" + name + ".md").encode(), self.native["SKILL.md"])

    def test_zip_determinism_and_members(self):
        a = PKG.archive(self.sources)
        self.assertEqual(a, PKG.archive(self.sources))
        with ZipFile(BytesIO(a)) as zipfile:
            self.assertIsNone(zipfile.testzip())
            self.assertEqual(zipfile.namelist(), ["__main__.py"] + [
                "agent-skillstack-wei/" + k for k in sorted(self.sources)])
            self.assertEqual(zipfile.read("__main__.py"), PKG.BOOT)
            for k, data in self.sources.items():
                self.assertEqual(zipfile.read("agent-skillstack-wei/" + k), data)


if __name__ == "__main__":
    unittest.main()
