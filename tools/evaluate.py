"""Offline CLI observations and separate, simulated native context reads."""
import argparse
import contextlib
import hashlib
import io
import json
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
CASES = ROOT / "tests/routes.json"


def evaluate(source, native, tokenizer=None):
    # Only run trusted local project code. Observe the real CLI loader per invocation.
    main = runpy.run_path(str(source / "flow.py"))["main"]
    env = main.__globals__
    read = env["read_bundled"]
    cli_reads = []

    def observe(name):
        cli_reads.append(name)
        return read(name)

    env["read_bundled"] = observe
    rows, cache, seen = [], {}, set()
    for n, (group, task, expected, *state) in enumerate(json.loads(CASES.read_bytes()), 1):
        session, event = (state + [None, None])[:2]
        session = session or n
        if event == "lost":
            cache = {key: value for key, value in cache.items() if key[0] != session}
        cli_reads.clear()
        with contextlib.redirect_stdout(io.StringIO()) as out:
            if main(["plan", task, "--format", "json"]):
                raise ValueError(task)
        plan = json.loads(out.getvalue())
        actual = plan["route"]["id"]
        paths, chunks, repeats = [], [], 0

        def load(name):
            nonlocal repeats
            key = (session, name)
            path = native / name
            if path.resolve() != path or native not in path.parents:
                raise ValueError(name)
            stat = path.stat()
            version = (stat.st_size, stat.st_mtime_ns)
            if event == "changed" and name == target:
                cache.pop(key, None)
            if key not in cache or cache[key][0] != version:
                text = path.read_text(encoding="utf-8")
                cache[key] = (version, text)
                repeats += int(key in seen)
                seen.add(key)
                paths.append(name)
                chunks.append(text)
            return cache[key][1]

        if actual != "direct":
            target = plan["path"].replace("/SKILL.md", "/rule.md")
            root = load("SKILL.md")
            if f"({target})" not in root and f"({target})" not in load("ROUTES.md"):
                raise ValueError(target)
            load(target)
        rows.append(dict(case=n, group=group, expected=expected, actual=actual,
                         correct=actual == expected, cli_reads=len(cli_reads),
                         cli_repeats=len(cli_reads)-len(set(cli_reads)), paths=paths,
                         reads=len(paths), repeats=repeats, chars=sum(map(len, chunks)),
                         estimated_tokens=None if tokenizer is None else sum(
                             len(tokenizer.encode(c, add_special_tokens=False).ids) for c in chunks)))
    totals = {k: sum(row[k] for row in rows) for k in
              ("correct", "cli_reads", "cli_repeats", "reads", "repeats", "chars")}
    totals["accuracy"] = totals["correct"] / len(rows)
    totals["estimated_tokens"] = sum(r["estimated_tokens"] for r in rows) if tokenizer else None
    return dict(samples_sha256=hashlib.sha256(CASES.read_bytes()).hexdigest(),
                cases=len(rows), totals=totals, rows=rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="trusted checkout")
    parser.add_argument("native", type=Path, help="matching native build")
    parser.add_argument("--tokenizer", type=Path, help="optional local tokenizer.json")
    args = parser.parse_args()
    encoder = None
    if args.tokenizer:
        from tokenizers import Tokenizer
        encoder = Tokenizer.from_file(str(args.tokenizer))
        encoder.no_truncation()
        encoder.no_padding()
    report = evaluate(args.source.resolve(), args.native.resolve(), encoder)
    report["tokenizer_sha256"] = hashlib.sha256(args.tokenizer.read_bytes()).hexdigest() if encoder else None
    print(json.dumps(report, indent=2))
