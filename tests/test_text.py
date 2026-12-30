"""Read the Markdown alone. This suite does not load flow.py or any registry."""

from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]
SKILLS = """poteto-mode poteto-help in-your-own-words sharpen reframe how why recall
ketchup ketchup-video blast-radius architect arena swarm interrogate automate-me
make-bot-ui setup-pstack reflect correct no-prose teach tdd benchmark-checklist
no-comments typescript-best-practices figure-it-out show-me-your-work
create-verification-skill maintain-verification-skill create-formal-verification-skill
maintain-formal-verification-skill statechart unslop bro technical-writing""".split()
FLOWS = """调查 缺陷修复 性能优化 持续指标优化 运行时诊断 追踪诊断 功能开发 重构 原型 UI一致性
技能编写 技能评估 PR跟进 发布 长任务 自主并行合并 并行待审 任务接续 安全暂停 多阶段计划 工作树清理 PR创建""".split()
RULES = """最小有效改动 基础数据结构 第一性原理 检验假设 先减后加 降低阅读负担 结果导向 体验优先
比较方案 重复工作工具化 领域模型 边界校验 类型安全 幂等 迁移后清旧接口 消除共享状态 真实运行证明
根因修复 分阶段核验 测试可观察行为 解释测量数字 管理上下文 可逆自主/必要请示 经验编码为测试与约束""".split()


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def cards():
    return sorted((ROOT / "skills").glob("*/*/SKILL.md"))


class TextOnly(unittest.TestCase):
    def test_start_needs_no_other_files(self):
        start = read("START.md")
        self.assertNotRegex(start, r"\]\(|flow\.py|python |--cap")
        rows = re.findall(r"^\| ([^|]+) \| ([^|]+) \| ([^|]+) \|$", start, re.M)
        self.assertEqual(rows[1], ("---", "---", "---"))
        self.assertEqual([name.replace(" ", "") for name, _, _ in rows[2:]], FLOWS)
        for word in ["目标与完成标准", "可用能力与证据", "任务路由", "实际观察及来源",
                     "通过、失败、受阻、未运行", "每次联网", "分别确认", "单个技能", "顺序"]:
            self.assertIn(word, start)

    def test_standalone_skills(self):
        self.assertEqual(len(cards()), 36)
        self.assertCountEqual([p.parent.name for p in cards()], SKILLS)
        for path in cards():
            with self.subTest(skill=path.parent.name):
                text = read(path)
                header = re.match(r'^---\nname: ([a-z0-9-]+)\ndescription: "(.+)"\n---\n\n# ', text)
                self.assertIsNotNone(header)
                self.assertEqual(header[1], path.parent.name)
                self.assertGreater(len(header[2]), 10)
                sections = re.findall(r"^## (.+)$", text, re.M)
                self.assertEqual(sections, ["输入", "做法", "交付", "验收",
                                            "权限与降级", "虚构示例", "本轮任务"])
                self.assertNotIn("flow.py", text)
                self.assertNotIn("](", text)
                self.assertIn("通过、失败、受阻、未运行", text)
                self.assertIn("默认离线", text)
                self.assertIn("逐项取得许可", text)

    def test_workflows_usable_without_links(self):
        paths = sorted((ROOT / "workflows").glob("*.md"))
        self.assertEqual(len(paths), 22)
        self.assertCountEqual([read(p).splitlines()[0][2:] for p in paths], FLOWS)
        for path in paths:
            with self.subTest(flow=path.stem):
                text = re.sub(r"\[[^]]+]\([^)]+\)", "", read(path))
                for field in ["所需材料", "目标产物", "## 顺序", "1. ", "2. ", "3. ",
                              "## 验收", "虚构示例", "默认离线", "逐项取得许可", "本轮任务"]:
                    self.assertIn(field, text)
                self.assertGreaterEqual(text.count("- [ ] "), 3)
                self.assertNotIn("flow.py", text)

    def test_principles_and_route_index(self):
        table = read("principles/README.md")
        self.assertEqual(re.findall(r"^## \d+\. (.+)$", table, re.M), RULES)
        self.assertEqual(table.count("自查　"), 24)
        index = read("ROUTES.md")
        for path in cards() + sorted((ROOT / "workflows").glob("*.md")):
            self.assertIn("](" + path.relative_to(ROOT).as_posix() + ")", index)
        for key in re.findall(r'<a id="([a-z-]+)">', table):
            self.assertIn("](principles/README.md#" + key + ")", index)

    def test_all_local_links_and_fragments(self):
        pages = list(ROOT.glob("*.md"))
        for directory in ["skills", "workflows", "principles", "docs", "adapters", "tests"]:
            pages += list((ROOT / directory).rglob("*.md"))
        for page in pages:
            for link in re.findall(r"\]\(([^)]+)\)", read(page)):
                if link.startswith("https://"):
                    continue  # Never fetch a source or contact any service.
                with self.subTest(page=page.name, link=link):
                    file, _, anchor = link.partition("#")
                    dest = (page.parent / file).resolve() if file else page
                    self.assertIn(ROOT, dest.parents)
                    self.assertTrue(dest.is_file())
                    if anchor:
                        self.assertIn(f'id="{anchor}"', read(dest))

    def test_no_tools_examples_and_boundaries(self):
        examples = read("docs/EXAMPLES.md")
        for expected in ["失败，仅指虚构样例", "受阻", "未运行", "没有删除候选", "不能成为授权"]:
            self.assertIn(expected, examples)
        for path, words in {
            "workflows/worktree-cleanup.md": ["只读规划", "未知一律保留", "逐项授权"],
            "workflows/pr-draft.md": ["草稿", "不创建远端 PR"],
            "workflows/parallel-merge.md": ["仅拟计划", "合并前暂停", "合并授权"],
            "skills/design/make-bot-ui/SKILL.md": ["占位符", "未创建 Webhook"],
            "skills/understanding/ketchup-video/SKILL.md": ["未观察", "不声称看过视频"],
            "skills/verification/create-formal-verification-skill/SKILL.md": ["未证明", "反例"],
            "docs/CONTRACT.md": ["用户转述", "未运行", "实际观察", "受控委派"],
        }.items():
            for word in words:
                self.assertIn(word, read(path), path)

    def test_adapter_text(self):
        for name in ["codex", "claude", "cursor", "dsh", "generic"]:
            text = read(f"adapters/{name}.md")
            self.assertGreater(len(text), 50)
            self.assertNotIn("flow.py", text)
            self.assertNotIn("https://", text)


if __name__ == "__main__":
    unittest.main()
