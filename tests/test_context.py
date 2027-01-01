"""Local, explicit, bounded context selection."""
from pathlib import Path
import runpy
import json
import sys
import subprocess
import unittest

ROOT = Path(__file__).resolve().parents[1]
TOOL = ROOT / "tools/context.py"
select = runpy.run_path(str(TOOL))["select"]
SRC = "class A:\n    @property\n    def n(self):\n        return 7\n\ndef other(): pass\n"


class Context(unittest.TestCase):
    def test_no_auto_scan_and_one_read(self):
        reads = []
        def read(name):
            reads.append(name)
            return SRC
        allowed = {"a.py"}
        for q in ("你好", "a.py", "x.py::n", "../a.py::other", "/a.py::other"):
            self.assertFalse(select(q, allowed, read)["context"])
        self.assertEqual(reads, [])
        out = select("a.py::A.n a.py::A.n a.py::other", allowed, read)
        self.assertEqual(reads, ["a.py"])
        self.assertEqual(out["context"].count("@property"), 1)

    def test_invalidation_and_reset(self):
        def run(src, state=None):
            return select("a.py::A.n", {"a.py"}, lambda _: src, state)
        one = run(SRC)
        self.assertNotIn("other", one["context"])
        self.assertEqual(run(SRC, one["state"])["reused"], ["a.py::A.n"])
        self.assertIn("return 9", run(SRC.replace("7", "9"), one["state"])["context"])
        self.assertTrue(run(SRC)["context"])
        self.assertEqual(run("invalid !", one["state"])["state"], {})

    def test_no_partial_or_ambiguous_source(self):
        for src, limit in [(SRC, 5), (SRC + SRC, 4096), ("", 4096)]:
            out = select("a.py::other", {"a.py"}, lambda _: src, limit=limit)
            self.assertEqual(out["skipped"], ["a.py::other"])
            self.assertEqual(out["context"], "")

    def test_cli(self):
        result = subprocess.run([sys.executable, "-IBS", str(TOOL), "--allow", "flow.py"],
                                cwd=ROOT, input=b'{"task":"flow.py::normalize"}',
                                capture_output=True, check=True)
        text = json.loads(result.stdout)["context"]
        self.assertIn("def normalize(", text)
        self.assertNotIn("def matches(", text)

    def test_prepare_is_opt_in_and_does_not_hide_gaps(self):
        prepare = runpy.run_path(str(TOOL))["prepare"]
        task = "a.py::A.n a.py::missing"
        first = select(task, ["a.py"], lambda _: SRC)
        self.assertEqual(first["skipped"], ["a.py::missing"])
        prompt = prepare(task, first)
        self.assertEqual(prompt.count("return 7"), 1)
        self.assertEqual(prompt.count(task), 1)
        again = select(task, ["a.py"], lambda _: SRC, first["state"])
        self.assertNotIn("return 7", prepare(task, again))
        self.assertIn("已核对未变", prepare(task, again))
        self.assertEqual(prepare("hello", select("hello", [], None)), "hello")
