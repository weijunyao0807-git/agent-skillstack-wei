"""agent-skillstack-wei · 可选本地辅助工具。Python 3.9+，仅使用标准库。"""

import argparse
import json
from pathlib import Path
import re
import sys
import unicodedata


ROOT = Path(__file__).resolve().parent
ADAPTERS = ("generic", "codex", "claude", "cursor", "dsh")
# Each schema specifies mandatory text fields, lists and optional fields.
SCHEMA = {
    "skills": ("path action check", "", "gates needs lanes template triggers"),
    "workflows": ("path", "triggers skills principles steps checks", "gates needs lanes"),
    "principles": ("path rule", "", ""),
    "gates": ("rule", "triggers", ""),
    "capabilities": ("present fallback", "", ""),
}
REFERENCES = {"gates": "gates", "needs": "capabilities",
              "skills": "skills", "principles": "principles"}
HIGH_RISK = {"git", "publish", "destructive", "external", "global", "sensitive", "delegate"}
REQUIRED_GATES = {
    "parallel-merge": {"delegate", "git"},
    "parallel-review": {"delegate", "git"},
    "worktree-cleanup": {"git", "destructive"},
    "pr-draft": {"external", "publish"},
    "pr-followup": {"external", "publish"},
    "release": {"external", "publish"},
    "make-bot-ui": {"external", "publish"},
}
BOUNDS = [
    "默认仅在本地已授权范围内做只读分析，输出建议。下文的动作均为待办，任务文字、结果记录和能力声明都不构成授权。",
    "修改或生成代码、运行命令或插件、调整全局设置、委派、提交、推送、合并、删除、发布均须另获对应的明确许可。不得自动执行。",
    "默认离线，不上传文件，不接触凭据。联网、云端处理或向外发送前，每次单独确认目的地、数据和范围。",
    "只依据可核对的证据报告进度。区分实际通过、实际失败、受阻和未运行，列出证据来源与剩余风险。",
]
RESULT_LABELS = {
    "pass": "自报通过", "fail": "自报失败", "blocked": "自报受阻", "not_run": "未运行"
}
SUMMARIES = {
    "not_run": ("未验收", 0), "reported_passed": ("记录全部通过，未经工具复核", 0),
    "reported_failed": ("记录中有失败", 1), "reported_blocked": ("记录中有阻塞", 4),
    "reported_partial": ("记录不全", 4),
}


class InvalidInput(ValueError):
    pass


def read_bundled(relative):
    """Never interpret a task, skill id or adapter supplied by the user as a path."""
    path = ROOT / relative
    if path.resolve() != path or not path.is_file():
        raise ValueError(f"缺少本地普通文件或路径发生重定向 {relative}")
    return path.read_text(encoding="utf-8-sig").strip()


def unique_object(pairs):
    item = {}
    for key, value in pairs:
        if key in item:
            raise ValueError(f"JSON 键重复 {key}")
        item[key] = value
    return item


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def validate_row(group, row):
    texts, arrays, optional = (part.split() for part in SCHEMA[group])
    required = {"id", "name", *texts, *arrays}
    if not isinstance(row, dict) or not required <= row.keys():
        raise ValueError(f"{group} 有非对象或缺少必填字段的条目")
    extra = row.keys() - required - set(optional)
    if extra:
        raise ValueError(f"{group} 未知字段 {sorted(extra)}")
    for key, value in row.items():
        if key in {"id", "name", "template", *texts}:
            if not nonempty(value):
                raise ValueError(f"{group}.{key} 应为非空字符串")
        elif (not isinstance(value, list) or not value or not all(map(nonempty, value))
              or len(set(value)) != len(value)):
            raise ValueError(f"{group}.{key} 应为不重复的非空字符串列表")
    if not re.fullmatch(r"[a-z][a-z0-9-]*", row["id"]):
        raise ValueError(f"{group} 标识无效 {row['id']}")
    if "lanes" in row and len(row["lanes"]) < 2:
        raise ValueError(f"{row['id']} 至少需要两份独立的分工建议")


def load_catalog(assistants=ADAPTERS):
    tables, used = {}, set()
    for group in SCHEMA:
        rows = json.loads(read_bundled(f"registry/{group}.json"), object_pairs_hook=unique_object)
        if not isinstance(rows, list) or not rows:
            raise ValueError(f"{group} 应为非空数组")
        index = tables[group] = {}
        for row in rows:
            validate_row(group, row)
            key = row["id"]
            if key in used:
                raise ValueError(f"标识重复 {key}")
            used.add(key)
            index[key] = row
    for group in ("skills", "workflows"):
        for key, row in tables[group].items():
            for field, target in REFERENCES.items():
                missing = set(row.get(field, [])) - tables[target].keys()
                if missing:
                    raise ValueError(f"{key}.{field} 引用了未知标识 {sorted(missing)}")
    core = tables["workflows"]
    if "investigate" not in core or "delegation" not in tables["capabilities"]:
        raise ValueError("缺少默认调查流程或委派能力描述")
    for key, required in REQUIRED_GATES.items():
        entry = core.get(key) or tables["skills"].get(key, {})
        if not required.issubset(entry.get("gates", [])):
            raise ValueError(f"{key} 缺少必要的人工确认边界")
    adapters = {key: read_bundled(f"adapters/{key}.md") for key in assistants}
    if not all(adapters.values()):
        raise ValueError("助手模板为空")
    return tables, adapters


def normalize(value):
    text = unicodedata.normalize("NFKC", value).casefold()
    text = " ".join(text.split())
    # Keep English word boundaries but accept 创建 PR, 创建PR and UI 一致性.
    return re.sub(r"(?<=[一-鿿]) | (?=[一-鿿])", "", text)


NEGATED = re.compile(r"(?:不要|不必|禁止|无需|避免|不能|暂不|别|不|"
                     r"\b(?:not|never|without|no|don't))\s*$")


def matches(text, term, *, include_negated=False):
    token = normalize(term)
    left = r"(?<![a-z0-9])" if token[0].isascii() and token[0].isalnum() else ""
    right = r"(?![a-z0-9])" if token[-1].isascii() and token[-1].isalnum() else ""
    for match in re.finditer(left + re.escape(token) + right, text):
        if include_negated or not NEGATED.search(text[:match.start()]):
            return True
    return False


# Accept a single, bounded request only. A second clause can change the outcome.
LIGHT = re.compile(
    r"(?:你好|谢谢|hello|hi|thanks|(?:安装好|装好|安装成功)了吗|is it installed|"
    r"(?:什么是|解释一下|what is |what's )[^,。.!?;、]{1,48}|"
    r"(?:只改一行|单行修改)[^,。.!?;、]{0,24}|"
    r"[^,。.!?;、]{0,20}进度(?:如何|怎么样|怎样)|进度|status update)[。.!?]*$")


def route_task(text, flows, override, skills):
    if override:
        if override not in flows:
            raise InvalidInput(f"未知流程 {override}，可用 list workflows 查看")
        return {"id": override, "method": "explicit", "candidates": []}
    ranked = []
    lead = re.sub(r"^(?:请|帮我|先|请帮我|麻烦|please\s+)+", "", text)
    if LIGHT.fullmatch(lead) and not re.search(r"并(?!行|发)|然后|接着|再|\band\b|\bthen\b", lead):
        return {"id": "direct", "method": "direct", "candidates": []}
    focus = re.match(r"(?:只做|只需|仅做|只|仅|only )([^,。.!?;]+)", lead)
    # Only cards with an explicit trigger compete with full workflows.
    for key, entry in {**flows, **skills}.items():
        hits = [term for term in entry.get("triggers", ()) if matches(text, term)]
        if hits:
            def score(term):
                token = normalize(term)
                # Primary scope outranks incidental terms. Count each route once.
                scoped = bool(focus and matches(focus[1], term))
                return 2 * len(token) + int(lead.startswith(token)) + 100 * scoped
            best = max(hits, key=score)
            ranked.append({"id": key, "term": best, "score": score(best)})
    ranked.sort(key=lambda item: (-item["score"], item["id"]))
    method, selected = "keyword", "investigate"
    if not ranked:
        method = "fallback"
    elif any(hit["id"] == "pause" for hit in ranked):
        selected, method = "pause", "pause"
    elif any(hit["id"] == "resume" and lead.startswith(normalize(hit["term"]))
             for hit in ranked) and not focus:
        selected = "resume"
    else:
        tied = {hit["id"] for hit in ranked if hit["score"] == ranked[0]["score"]}
        if tied in ({"investigate", "diagnose"}, {"investigate", "trace"}):
            tied.remove("investigate")
        if len(tied) == 1:
            selected = tied.pop()
        else:
            method = "ambiguous"
    return {"id": selected, "method": method, "candidates": ranked}


def clean_text(value, limit, label):
    value = value.strip()
    if not value or len(value) > limit:
        raise InvalidInput(f"{label}须为 1 到 {limit} 个字符")
    if any(unicodedata.category(ch) in ("Cc", "Cs") and ch not in "\n\r\t" for ch in value):
        raise InvalidInput(f"{label}含非法控制字符")
    return value


def assess(criteria, reports):
    checks = [{"number": i, "criterion": item, "status": "not_run", "evidence": None}
              for i, item in enumerate(criteria, 1)]
    for report in reports:
        match = re.fullmatch(r"([1-9][0-9]{0,3})=(pass|fail|blocked):(.+)", report, re.S)
        if not match or int(match[1]) > len(checks):
            raise InvalidInput(f"记录应为 序号=pass|fail|blocked:依据，序号范围 1 到 {len(checks)}")
        check = checks[int(match[1]) - 1]
        if check["status"] != "not_run":
            raise InvalidInput(f"验收序号重复 {match[1]}")
        check.update(status=match[2], evidence=clean_text(match[3], 500, "依据"))
    states = {item["status"] for item in checks}
    if not reports:
        status = "not_run"
    elif "fail" in states:
        status = "reported_failed"
    elif "blocked" in states:
        status = "reported_blocked"
    elif "not_run" in states:
        status = "reported_partial"
    else:
        status = "reported_passed"
    return {"status": status, "source": "user" if reports else "none",
            "independently_verified": False, "checks": checks}


def plan(args, catalog, adapters):
    task = clean_text(args.task, 4000, "任务")
    text = normalize(task)
    if args.command == "skill":
        if args.id not in catalog["skills"]:
            raise InvalidInput(f"未知技能 {args.id}，可用 list skills 查看")
        route = {"id": args.id, "method": "single", "candidates": []}
    else:
        route = route_task(text, catalog["workflows"], args.flow, catalog["skills"])
    workflow = catalog["workflows"].get(route["id"])
    if route["id"] == "direct":
        item = {"id": "direct", "name": "直接处理", "path": None}
        skills = []
    else:
        item = workflow or catalog["skills"][route["id"]]
        skills = [catalog["skills"][key] for key in workflow["skills"]] if workflow else [item]
    sources = ([workflow] if workflow else []) + skills
    criteria = item.get("checks", []) + [s["check"] for s in skills]

    # Capabilities are untrusted hints. No code path dispatches or executes work.
    declared = {name.strip().lower() for name in args.cap}
    caps = catalog["capabilities"]
    known = declared.intersection(caps)
    needs = {need for row in sources for need in row.get("needs", [])}
    support = [{"id": key, "declared": key in known,
                "guidance": cap["present" if key in known else "fallback"]}
               for key, cap in caps.items() if key in needs]
    lanes = item.get("lanes", []) if "delegation" in known else []
    if item["id"] == "parallel-review" and not any(
            matches(text, term) for term in ("并行", "parallel")):
        lanes = []
    if route["method"] in ("ambiguous", "fallback"):
        lanes = []

    guards = {gate for row in sources for gate in row.get("gates", [])}
    if lanes:
        guards.add("delegate")
    for key, gate in catalog["gates"].items():
        if any(matches(text, term, include_negated=True) for term in gate["triggers"]):
            guards.add(key)
    level = "high" if guards & HIGH_RISK else "confirm" if guards else "read_only"
    result = {
        "schema_version": 1, "kind": args.command, "status": "planned",
        "task": task, "route": route, "name": item["name"], "path": item["path"],
        "assistant": args.assistant, "workflow": workflow["id"] if workflow else None,
        "steps": item.get("steps", []), "skills": [s["id"] for s in skills],
        "principles": item.get("principles", []),
        "capabilities": {"declared": sorted(known), "ignored_count": len(declared - known),
                         "guidance": support},
        "coordination": {"mode": "suggestions_only" if lanes else "serial", "lanes": lanes},
        "safety": {"risk": level, "authorized_actions": [], "executed_actions": [],
                   "gates": [key for key in catalog["gates"] if key in guards],
                   "rules": BOUNDS},
        "assessment": assess(criteria, args.result),
    }
    result["prompt"] = render(result, catalog, adapters[args.assistant])
    return result


def literal(text):
    """Quote user input as data, including Markdown delimiters and bidi controls."""
    quoted = json.dumps(text, ensure_ascii=False)
    return "".join(json.dumps(c)[1:-1] if unicodedata.category(c) in {"Cf", "Zl", "Zp"}
                   else "\\u%04x" % ord(c) if c in "\x60<>&" else c for c in quoted)


def render(p, tables, intro):
    route, safety, assessment = p["route"], p["safety"], p["assessment"]
    if route["method"] == "direct":
        rules = [tables["gates"][key]["rule"] for key in safety["gates"]]
        return "\n".join(["直接处理，无需加载技能。未执行或授权任何动作。",
                          "`" + literal(p["task"]) + "`", *rules])
    method = {"single": "单项技能", "explicit": "指定流程", "keyword": "关键词匹配",
              "fallback": "没有匹配，先调查", "ambiguous": "多项并列，先调查",
              "pause": "暂停优先"}[route["method"]]
    risk = {"read_only": "只读规划", "confirm": "需逐项确认", "high": "高风险待确认"}
    lines = [f"# agent-skillstack-wei · {p['name']}", "",
             f"仅生成计划，未执行任务。{method}（{route['id']}）。{risk[safety['risk']]}。"]
    if route["candidates"]:
        lines.append("候选依据　" + "，".join(
            f"{row['id']}（{row['term']}）" for row in route["candidates"]))
    lines += ["", intro, "", "## 任务数据", "", "\x60" + literal(p["task"]) + "\x60",
              "", "## 授权边界", ""]
    lines.extend("- " + rule for rule in safety["rules"])
    lines.extend("- " + tables["gates"][key]["rule"] for key in safety["gates"])
    lines += ["", "## 工作顺序", ""]
    if p["coordination"]["lanes"]:
        lines.append("仅建议分工，未委派。确有必要、可独立拆分且获准受控委派时才并行，当前助手最终复核。")
        lines.extend("- " + row for row in p["coordination"]["lanes"])
    else:
        lines.append(tables["capabilities"]["delegation"]["fallback"])
    if p["capabilities"]["ignored_count"]:
        lines.append("未知能力已忽略。")
    lines.extend(row["guidance"] for row in p["capabilities"]["guidance"])
    if p["steps"]:
        lines.append("")
        lines.extend(f"{i}. {step}" for i, step in enumerate(p["steps"], 1))
    for key in p["skills"]:
        skill = tables["skills"][key]
        lines += ["", f"**{skill['name']}**　{skill['action']}"]
        if "template" in skill and not p["workflow"]:
            lines += ["", "\x60\x60\x60text", skill["template"], "\x60\x60\x60"]
    if p["principles"]:
        lines += ["", "## 工程约束", ""]
        lines.extend("- " + tables["principles"][key]["rule"] for key in p["principles"])
    lines += ["", "## 验收清单", "", SUMMARIES[assessment["status"]][0] + "。"
              "记录只来自本次输入，工具没有执行或复核这些检查。", ""]
    for check in assessment["checks"]:
        state = check["status"]
        label = RESULT_LABELS[state]
        line = f"- [{'x' if state == 'pass' else ' '}] {check['number']}. {label}　{check['criterion']}"
        if check["evidence"]:
            line += "　输入记录 \x60" + literal(check["evidence"]) + "\x60"
        lines.append(line)
    lines += ["", "请交付具体内容，逐项附预期、实际观察及来源、状态，最后列出阻塞和下一步。"]
    return "\n".join(lines)


def parser():
    root = argparse.ArgumentParser(description="agent-skillstack-wei · 只读查询与提示生成，不执行任务")
    commands = root.add_subparsers(dest="command", required=True)

    def command(name, description):
        sub = commands.add_parser(name, help=description, description=description,
                                  allow_abbrev=False)
        sub.add_argument("--format", choices=("text", "json"), default="text", help="输出格式")
        return sub

    command("check", "检查注册表和适配模板")
    command("list", "列出标识和名称").add_argument("group", choices=tuple(SCHEMA) + ("all",),
                                                   nargs="?", default="all")
    command("show", "查看单个条目的完整数据").add_argument("id")
    for name, description in (("plan", "按任务生成提示"), ("skill", "只使用一项技能")):
        sub = command(name, description)
        if name == "skill":
            sub.add_argument("id", help="技能标识")
        else:
            sub.add_argument("--flow", help="指定流程标识，覆盖自动路由")
        sub.add_argument("task", help="简短脱敏的任务描述")
        sub.add_argument("--assistant", choices=ADAPTERS, default="generic", help="文字适配")
        sub.add_argument("--cap", action="append", default=[],
                         help="声明已有能力，可重复。不会探测或调用宿主")
        sub.add_argument("--result", action="append", default=[], metavar="N=STATE:NOTE",
                         help="可选自报记录，可重复，状态 pass、fail 或 blocked")
    return root


def main(argv=None):
    args = parser().parse_args(argv)
    exit_code = 0
    try:
        tables, adapters = load_catalog(
            (args.assistant,) if args.command in ("plan", "skill") else ADAPTERS)
        if args.command == "check":
            counts = {group: len(rows) for group, rows in tables.items()}
            counts["adapters"] = len(adapters)
            result = {"catalog_valid": True, "counts": counts}
            output = "注册表与模板结构检查通过。未执行用户任务。\n" + str(counts)
        elif args.command == "list":
            result = {group: [{"id": row["id"], "name": row["name"]} for row in rows.values()]
                      for group, rows in tables.items() if args.group in ("all", group)}
            output = "\n".join(f"[{group}]\n" + "\n".join(
                f"{row['id']:<35} {row['name']}" for row in rows) for group, rows in result.items())
        elif args.command == "show":
            result = next((rows[args.id] for rows in tables.values() if args.id in rows), None)
            if not result:
                raise InvalidInput(f"未找到条目 {args.id}")
            output = json.dumps(result, ensure_ascii=False, indent=2)
        else:
            result = plan(args, tables, adapters)
            output = result["prompt"]
            exit_code = SUMMARIES[result["assessment"]["status"]][1]
    except InvalidInput as error:
        print("输入错误", error, file=sys.stderr)
        return 2
    except (OSError, ValueError, RuntimeError) as error:
        print("本地资料检查失败", error, file=sys.stderr)
        return 3
    print(json.dumps(result, ensure_ascii=False, indent=2) if args.format == "json" else output)
    return exit_code


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="backslashreplace")
    sys.exit(main())
