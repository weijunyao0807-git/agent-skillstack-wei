"""Install the bundled text skill locally. No network, shell or host configuration."""

import argparse
from hashlib import sha256
import os
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile, BadZipFile

from package import NAME, MANIFEST, native_files


# Only exact, unmodified earlier native bundles are eligible for an upgrade.
PREVIOUS = {
    "76c69f397c71dca4f248747c682decaeba97e8b564936ad1daf32dfca1ec7c7a",  # round 2
    "ca223ec5f86307ebdd5a3f2ce7784c2679a1e6833fe1efbf62a32002b14b8731",  # round 1
    "4c2866da06066aa6928f04990afbb1c1eeb2cb2d65ee0f09b7e532a842d7eae9",  # 004b513
    "9ad57aa42d33a6aebaf7e0c83259c62bb62743bd987320a592761b5817e106ed",
    "658fffffdb18dd517ab4ddde379165eae5b64c3fadbd3a7131414d4163d75628",
    "0a44115d2e56c81f0ed9f8a313d62b18d452f3134f1b4b5da61baf45da1a041a",
}


def fingerprint(files):
    return sha256(b"".join(k.encode("utf-8") + b"\0" + sha256(files[k]).digest()
                           for k in sorted(files))).hexdigest()


def payload(archive):
    with ZipFile(archive) as bundle:
        names = bundle.read(f"{NAME}/{MANIFEST}").decode("utf-8").splitlines()
        if names != sorted(set(names)) or any(
                not n or "\\" in n or ":" in n or any(part in ("", ".", "..") for part in n.split("/"))
                for n in names):
            raise ValueError("文件清单包含无效路径")
        entries = [f"{NAME}/{n}" for n in names]
        if sorted(bundle.namelist()) != sorted(["__main__.py", *entries]):
            raise ValueError("压缩包与文件清单不一致")
        files = native_files({k: bundle.read(f"{NAME}/{k}") for k in names})
    if (len({key.casefold() for key in files}) != len(files)
            or any(n != "agents/openai.yaml" and not n.endswith(".md") for n in files)
            or b"name: agent-skillstack-wei\n" not in files["SKILL.md"]):
        raise ValueError("技能入口或资源类型异常")
    return files


def snapshot(folder):
    checked = {}
    for entry in folder.rglob("*"):
        if entry.is_symlink() or entry.resolve() != entry:
            raise ValueError("保留已有链接或重定向目录")
        if entry.is_file():
            checked[entry.relative_to(folder).as_posix()] = entry.read_bytes()
        elif not entry.is_dir():
            raise ValueError("保留特殊文件")
    return checked


def install(parent, desired):
    parent = parent.expanduser().absolute()
    dest = parent / NAME
    if str(parent).startswith(("\\\\", "//")) or dest.resolve() != dest or dest.is_symlink():
        raise ValueError("请使用本机普通技能目录")
    old = snapshot(dest) if dest.is_dir() else None
    if old == desired:
        return "已是当前版本", dest
    if old is not None and (not old.keys() <= desired.keys() or fingerprint(old) not in PREVIOUS):
        raise ValueError("已存在同名技能或自定义修改，原文件已保留")
    if old is None and dest.exists():
        raise ValueError("安装位置已被占用")
    parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(prefix=".skill-install-", dir=parent) as tmp:
        stage = Path(tmp)
        changed = [n for n in desired if old is None or old.get(n) != desired[n]]
        for name in changed:
            p = stage / name
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(desired[name])
        if old is None:
            if dest.exists() or dest.is_symlink():
                raise ValueError("目标目录已变化，已停止")
            stage.rename(dest)
        else:
            applied = []
            try:
                for name in changed:
                    target = dest / name
                    if name not in old:
                        if target.resolve() != target or target.exists():
                            raise ValueError("New license file already exists or is redirected")
                        with target.open("xb") as handle:
                            handle.write(desired[name])
                        applied.append(name)
                        continue
                    if target.resolve() != target or target.read_bytes() != old[name]:
                        raise ValueError("原技能在更新时发生变化，已停止")
                    (stage / name).replace(target)
                    applied.append(name)
                if snapshot(dest) != desired:
                    raise ValueError("安装后内容核对失败")
            except Exception:
                for name in reversed(applied):
                    target = dest / name
                    if target.resolve() == target and target.read_bytes() == desired[name]:
                        if name in old:
                            target.write_bytes(old[name])
                        else:
                            target.unlink()
                raise
    if snapshot(dest) != desired:
        raise ValueError("安装后内容核对失败")
    return "已安装" if old is None else "已更新", dest


def main():
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="backslashreplace")
    home = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex")
    parser = argparse.ArgumentParser(description="离线安装 agent-skillstack-wei")
    parser.add_argument("--skills-dir", type=Path, default=home / "skills",
                        help="接收单一 SKILL.md 入口的本地技能目录，默认为 Codex")
    args = parser.parse_args()
    try:
        status, folder = install(args.skills_dir, payload(sys.argv[0]))
        print(f"{status}　{folder}")
    except (OSError, ValueError, BadZipFile, KeyError, RuntimeError) as exc:
        print("未完成安装", exc, file=sys.stderr)
        return 1
    return 0
