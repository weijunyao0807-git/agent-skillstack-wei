"""Explicit local builds only. No install, Git command, plugin or network access."""

import argparse
from io import BytesIO
from pathlib import Path, PurePosixPath
import re
import sys
from zipfile import ZIP_STORED, ZipFile, ZipInfo


ROOT = Path(__file__).resolve().parents[1]
NAME = "agent-skillstack-wei"
# The ZIP is a Python application. Only this bootstrap lives outside the source folder.
BOOT = b'''import sys
sys.path.insert(0, sys.argv[0] + "/agent-skillstack-wei/tools")
from install import main
raise SystemExit(main())
'''
MANIFEST = "tools/files.txt"
NATIVE = ("skills/", "workflows/", "principles/", "adapters/")
NATIVE_EXTRA = {"SKILL.md", "START.md", "ROUTES.md", "agents/openai.yaml",
                "docs/CONTRACT.md", "docs/EXAMPLES.md", "LICENSE.md", "THIRD_PARTY_NOTICES.md"}


def source_files():
    manifest = ROOT / MANIFEST
    if manifest.resolve() != manifest:
        raise ValueError("unexpected manifest link")
    names = manifest.read_text(encoding="utf-8").splitlines()
    if names != sorted(set(names)) or MANIFEST not in names:
        raise ValueError("invalid source manifest")
    files = {}
    for name in names:
        if (not re.fullmatch(r"[a-zA-Z0-9._/-]+", name) or ".." in name
                or name.startswith("/") or PurePosixPath(name).as_posix() != name
                or any(part.startswith(".") for part in name.split("/"))
                and name not in {".gitattributes", ".gitignore"}):
            raise ValueError(f"unsafe entry: {name}")
        if name not in {".gitattributes", ".gitignore", MANIFEST} and not name.endswith(
                (".md", ".py", ".yaml", ".json", ".ps1")):
            raise ValueError(f"unsupported entry: {name}")
        path = ROOT / name
        if path.resolve() != path or not path.is_file() or ROOT not in path.parents:
            raise ValueError(f"missing file or redirected path: {name}")
        files[name] = path.read_text(encoding="utf-8").encode("utf-8")
    return files


def native_files(files):
    """Keep the root discovery entry only, and update every nested card link."""
    bundle = {}
    for name, raw in files.items():
        if name in NATIVE_EXTRA or name.startswith(NATIVE) and name.endswith(".md"):
            target = name.replace("/SKILL.md", "/rule.md")
            if target in bundle:
                raise ValueError(f"duplicate path: {target}")
            bundle[target] = raw.replace(b"/SKILL.md", b"/rule.md")
    entries = [name for name in bundle if PurePosixPath(name).name.lower() == "skill.md"]
    if entries != ["SKILL.md"] or not NATIVE_EXTRA.issubset(bundle):
        raise ValueError("expected a single, complete native entry")
    return bundle


def archive(files):
    stream = BytesIO()
    with ZipFile(stream, "w") as bundle:
        entries = {f"{NAME}/{name}": data for name, data in files.items()}
        entries["__main__.py"] = BOOT
        for name, data in sorted(entries.items()):
            item = ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
            item.create_system = 3
            item.external_attr = 0o100644 << 16
            item.compress_type = ZIP_STORED
            bundle.writestr(item, data)
    return stream.getvalue()


def write_once(path, content):
    if path.resolve() != path or ROOT not in path.parents:
        raise ValueError("destination outside the local build or redirected")
    if path.exists():
        if not path.is_file() or path.read_bytes() != content:
            raise ValueError(f"preserving existing different file: {path.name}")
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("xb") as handle:
        handle.write(content)


def main():
    parser = argparse.ArgumentParser(description="Build locally. Never installs or overwrites.")
    parser.add_argument("target", choices=("zip", "codex"))
    args = parser.parse_args()
    sources = source_files()
    if args.target == "zip":
        target = ROOT / f"{NAME}.zip"
        write_once(target, archive(sources))
        print(f"{target.name} ({len(sources)} files)")
    else:
        target = ROOT / "dist" / NAME
        if target.resolve() != target:
            raise ValueError("redirected build location")
        bundle = native_files(sources)
        if target.exists():
            actual = {p.relative_to(target).as_posix() for p in target.rglob("*") if p.is_file()}
            if actual != set(bundle):
                raise ValueError("preserving existing unmatched folder")
        for name, raw in bundle.items():
            write_once(target / name, raw)
        print(f"dist/{NAME} ({len(bundle)} files, one SKILL.md)")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as error:
        sys.exit(str(error))
