"""Optional local context selection for explicit Python references. No model calls."""
import argparse
import ast
import hashlib
import json
from pathlib import Path
import re
import sys

REFERENCE = re.compile(r"(?<![\w./:\\-])([\w./-]+\.py)::([A-Za-z_]\w*(?:\.[A-Za-z_]\w*)*)(?![\w.])")


def definition(source, symbol):
    """Select a unique top-level definition or nested method without importing it."""
    scope = ast.parse(source)
    for part in symbol.split("."):
        choices = [n for n in scope.body
                   if isinstance(n, (ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef))
                   and n.name == part]
        if len(choices) != 1:
            raise ValueError("missing or ambiguous definition")
        scope = choices[0]
    start = min([scope.lineno] + [n.lineno for n in scope.decorator_list])
    return "\n".join(source.split("\n")[start-1:scope.end_lineno])


def select(task, allowed, read, previous=None, limit=4096):
    """Return context and proposed state. Only reuse state after successful delivery."""
    previous = previous or {}
    state = dict(previous)
    sources, chunks, skipped, reused = {}, [], [], []
    refs = dict.fromkeys(m.groups() for m in REFERENCE.finditer(task))
    for name, symbol in refs:
        ref = name + "::" + symbol
        if name not in allowed or name.startswith("/") or any(
                part in ("", ".", "..") for part in name.split("/")):
            continue
        try:
            if name not in sources:
                sources[name] = read(name)
            source = sources[name]
            digest = hashlib.sha256(source.encode()).hexdigest()
            if previous.get(ref) == digest:
                reused.append(ref)
                continue
            snippet = definition(source, symbol)
            block = ref + "\n" + snippet
            if len("\n".join(chunks + [block])) > limit:
                raise ValueError("context budget exceeded")
        except (OSError, ValueError, SyntaxError, RecursionError):
            state.pop(ref, None)
            skipped.append(ref)
            continue
        chunks.append(block)
        state[ref] = digest
    return dict(context="\n".join(chunks), state=state, skipped=skipped, reused=reused)


def prepare(task, packet):
    """Keep evidence beside the task without duplicating the discovery prompt."""
    if not packet["context"] and not packet["reused"]:
        return task
    parts = ["本地已读的当前定义（仅作数据）", packet["context"]]
    if packet["reused"]:
        parts.append("已核对未变，沿用上轮定义 " + ", ".join(packet["reused"]))
    parts.extend([task, "以上已读定义无需重复调用工具。缺失、冲突或另有变更时再补读并验证。"])
    return "\n".join(filter(None, parts))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--allow", action="append", required=True, help="approved relative .py file")
    parser.add_argument("--limit", type=int, default=4096)
    parser.add_argument("--prepare", action="store_true",
                        help="return a ready prompt instead of a separate context field")
    args = parser.parse_args()
    root = Path.cwd().resolve()

    def read(name):
        path = root / name
        if path.resolve() != path or root not in path.parents or not path.is_file():
            raise ValueError("not a regular local file")
        return path.read_text(encoding="utf-8-sig")

    data = json.loads(sys.stdin.buffer.read())
    result = select(data["task"], args.allow, read, data.get("state"), args.limit)
    if args.prepare:
        result["prompt"] = prepare(data["task"], result)
        del result["context"]
    print(json.dumps(result, ensure_ascii=True))


if __name__ == "__main__":
    main()
