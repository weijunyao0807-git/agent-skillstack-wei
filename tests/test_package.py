"""Check the allowlisted source archive and the single-entry native build without writing."""
import importlib.util
from io import BytesIO
from pathlib import Path, PurePosixPath
import posixpath
import re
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
        expected = {".gitattributes", ".gitignore", "AGENTS.md", "README.md", "SKILL.md",
                    "START.md", "ROUTES.md", "flow.py"}
        for directory in ("adapters", "agents", "docs", "principles", "registry", "skills",
                          "tests", "tools", "workflows"):
            for f in (ROOT / directory).rglob("*"):
                if f.is_file() and f.suffix in {".md", ".py", ".json", ".yaml", ".ps1"}:
                    expected.add(f.relative_to(ROOT).as_posix())
        expected.add("tools/files.txt")
        self.assertEqual(set(self.sources), expected)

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

    def test_zip_determinism_and_members(self):
        a = PKG.archive(self.sources)
        self.assertEqual(a, PKG.archive(self.sources))
        with ZipFile(BytesIO(a)) as zipfile:
            self.assertIsNone(zipfile.testzip())
            self.assertEqual(zipfile.namelist(), ["agent-skillstack-wei/" + k for k in sorted(self.sources)])
            for k, data in self.sources.items():
                self.assertEqual(zipfile.read("agent-skillstack-wei/" + k), data)


if __name__ == "__main__":
    unittest.main()
