"""Regression checks for the optional planner and native entry replay."""
from pathlib import Path
import runpy
from tempfile import TemporaryDirectory
import unittest

ROOT = Path(__file__).resolve().parents[1]
EVAL = runpy.run_path(str(ROOT / "tools/evaluate.py"))
PKG = runpy.run_path(str(ROOT / "tools/package.py"))
FLOW = runpy.run_path(str(ROOT / "flow.py"))


class Routing(unittest.TestCase):
    def test_scope_controls_and_deduplication(self):
        catalog, adapters = FLOW["load_catalog"]()
        for task, want in [
            ("保存进度", "pause"), ("什么是并发？", "direct"),
            ("什么是重构并修复缺陷", "fix"), ("接力续做，排查死锁", "resume"),
            ("修复交接页面崩溃", "fix"), ("修复修复修复", "fix"),
            ("only investigate, do not deploy", "investigate"),
        ]:
            with self.subTest(task=task):
                args = FLOW["parser"]().parse_args(["plan", task])
                result = FLOW["plan"](args, catalog, adapters)
                self.assertEqual(result["route"]["id"], want)
                ids = [hit["id"] for hit in result["route"]["candidates"]]
                self.assertEqual(len(ids), len(set(ids)))
                self.assertFalse(result["safety"]["authorized_actions"])
                if want == "direct":
                    self.assertIsNone(result["path"])
                    self.assertFalse(result["skills"])
        args = FLOW["parser"]().parse_args(["plan", "你好", "--flow", "ui"])
        self.assertEqual(FLOW["plan"](args, catalog, adapters)["workflow"], "ui")

    def test_replay(self):
        with TemporaryDirectory(dir=ROOT) as folder:
            native = Path(folder).resolve()
            for name, data in PKG["native_files"](PKG["source_files"]()).items():
                path = native / name
                path.parent.mkdir(exist_ok=True, parents=True)
                path.write_bytes(data)
            report = EVAL["evaluate"](ROOT, native)
            self.assertEqual(report, EVAL["evaluate"](ROOT, native))
        self.assertEqual([r for r in report["rows"] if not r["correct"]], [])
        self.assertIsNone(report["totals"]["estimated_tokens"])
        for row in report["rows"]:
            self.assertEqual(row["cli_reads"], 6)
            self.assertEqual(row["cli_repeats"], 0)
            if row["actual"] == "direct":
                self.assertEqual(row["paths"], [])
        repair = [r for r in report["rows"] if r["group"] == "failure"]
        self.assertEqual([r["reads"] for r in repair], [2, 0, 1, 1])
        self.assertEqual(repair[-1]["paths"], ["workflows/investigate.md"])
        relay = [r for r in report["rows"] if r["group"] == "handoff"]
        self.assertEqual([r["reads"] for r in relay], [2, 2, 0, 0])
        self.assertEqual(relay[1]["repeats"], 1)
