#!/usr/bin/env python3
"""Install shared Codex skills using symlinks; Python 3.10+, Linux/macOS."""

from __future__ import annotations

import argparse
from contextlib import contextmanager
from dataclasses import dataclass
import json
import os
from pathlib import Path
import re
import sys


ROOT = Path(__file__).resolve().parents[2]


class ConfigurationError(ValueError):
    """An invalid catalog or an installation conflict."""


@dataclass(frozen=True)
class Entry:
    name: str
    kind: str
    source: Path
    requires: tuple[str, ...]


def load_catalog(root: Path = ROOT) -> tuple[str, list[Entry]]:
    root = root.resolve()
    data = json.loads((root / "catalog.json").read_text(encoding="utf-8"))
    if not isinstance(data, dict) or data.get("format_version") != 1:
        raise ConfigurationError("catalog.json 的 format_version 必须为 1")
    version = data.get("version")
    if not isinstance(version, str) or not re.fullmatch(r"\d+\.\d+\.\d+", version):
        raise ConfigurationError("version 必须采用 x.y.z 格式")
    records = data.get("entries")
    if not isinstance(records, list) or not records:
        raise ConfigurationError("entries 必须是非空列表")

    entries: list[Entry] = []
    names: set[str] = set()
    sources: set[Path] = set()
    for record in records:
        if not isinstance(record, dict):
            raise ConfigurationError("每项 entry 必须是对象")
        name, kind, relative = (record.get(key) for key in ("name", "kind", "path"))
        if not isinstance(name, str) or not re.fullmatch(r"se-[a-z0-9]+(?:-[a-z0-9]+)*", name):
            raise ConfigurationError(f"技能标识无效：{name!r}")
        if name in names:
            raise ConfigurationError(f"技能标识重复：{name}")
        if kind not in ("role", "skill"):
            raise ConfigurationError(f"{name} 的 kind 必须为 role 或 skill")
        if not isinstance(relative, str) or not relative or Path(relative).is_absolute():
            raise ConfigurationError(f"{name} 必须使用仓库内的相对路径")
        source = (root / relative).resolve()
        if source == root or not source.is_relative_to(root) or not source.is_dir():
            raise ConfigurationError(f"{name} 的目录不存在或超出仓库")
        if source in sources:
            raise ConfigurationError(f"多个条目指向同一目录：{relative}")
        requires = record.get("requires")
        if not isinstance(requires, list) or any(not isinstance(item, str) for item in requires):
            raise ConfigurationError(f"{name} 的 requires 必须是字符串列表")
        if len(set(requires)) != len(requires) or name in requires:
            raise ConfigurationError(f"{name} 的依赖重复或包含自身")

        # This repository uses plain, single-line name/description fields.
        # Validate that convention without requiring a YAML dependency.
        lines = (source / "SKILL.md").read_text(encoding="utf-8").splitlines()
        if not lines or lines[0] != "---" or "---" not in lines[1:]:
            raise ConfigurationError(f"{name} 缺少 SKILL.md 元数据")
        header = lines[1:lines.index("---", 1)]
        for key in ("name", "description"):
            values = [line[len(key) + 1:].strip() for line in header if line.startswith(f"{key}:")]
            if len(values) != 1 or not values[0]:
                raise ConfigurationError(f"{name} 需要一个非空的 {key} 字段")
            if key == "name" and values[0] != name:
                raise ConfigurationError(f"{name} 与 SKILL.md 中的 name 不一致")
        if not (source / "agents" / "openai.yaml").is_file():
            raise ConfigurationError(f"{name} 缺少 agents/openai.yaml")
        entries.append(Entry(name, kind, source, tuple(requires)))
        names.add(name)
        sources.add(source)

    for entry in entries:
        missing = set(entry.requires) - names
        if missing:
            raise ConfigurationError(f"{entry.name} 引用了不存在的依赖：{', '.join(sorted(missing))}")
    graph = {entry.name: entry.requires for entry in entries}
    visiting: set[str] = set()
    visited: set[str] = set()

    def visit(name: str) -> None:
        if name in visiting:
            raise ConfigurationError(f"依赖存在循环：{name}")
        if name in visited:
            return
        visiting.add(name)
        for dependency in graph[name]:
            visit(dependency)
        visiting.remove(name)
        visited.add(name)

    for entry in entries:
        visit(entry.name)
    return version, entries


def owned_link(destination: Path, source: Path) -> bool:
    if not destination.is_symlink():
        return False
    link = Path(os.readlink(destination))
    if not link.is_absolute():
        link = destination.parent / link
    # Compare link destinations lexically so broken foreign links stay untouched.
    return Path(os.path.abspath(link)) == source


@contextmanager
def target_lock(target: Path):
    try:
        import fcntl
    except ImportError as exc:
        raise ConfigurationError("当前安装器支持 Linux/macOS；Windows 可在 WSL 中运行") from exc
    # Keep the lock file: deleting it could allow concurrent locks on two inodes.
    with (target / ".engineering-agents.lock").open("a", encoding="utf-8") as handle:
        fcntl.flock(handle, fcntl.LOCK_EX)
        try:
            yield
        finally:
            fcntl.flock(handle, fcntl.LOCK_UN)


def install(entries: list[Entry], target: Path) -> list[str]:
    target = target.expanduser().resolve()
    target.mkdir(parents=True, exist_ok=True)
    with target_lock(target):
        conflicts = [
            entry.name for entry in entries
            if os.path.lexists(target / entry.name)
            and not owned_link(target / entry.name, entry.source)
        ]
        if conflicts:
            raise ConfigurationError(f"已有同名内容，未安装任何链接：{', '.join(conflicts)}")
        created: list[tuple[Path, Path]] = []
        results: list[str] = []
        try:
            for entry in entries:
                destination = target / entry.name
                if owned_link(destination, entry.source):
                    results.append(f"已安装 {entry.name}")
                    continue
                destination.symlink_to(entry.source, target_is_directory=True)
                created.append((destination, entry.source))
                results.append(f"已创建 {entry.name} -> {entry.source}")
        except BaseException:
            for destination, source in reversed(created):
                if owned_link(destination, source):
                    destination.unlink()
            raise
    return results


def uninstall(entries: list[Entry], target: Path) -> list[str]:
    target = target.expanduser().resolve()
    if not target.exists():
        return ["目标目录不存在，无需卸载"]
    results: list[str] = []
    with target_lock(target):
        for entry in entries:
            destination = target / entry.name
            if owned_link(destination, entry.source):
                destination.unlink()
                results.append(f"已移除 {entry.name}")
            elif os.path.lexists(destination):
                results.append(f"已保留其他来源的内容 {entry.name}")
            else:
                results.append(f"未安装 {entry.name}")
    return results


def status(entries: list[Entry], target: Path) -> tuple[list[str], bool]:
    target = target.expanduser().resolve()
    results: list[str] = []
    complete = True
    for entry in entries:
        destination = target / entry.name
        if owned_link(destination, entry.source):
            state = "已安装"
        elif os.path.lexists(destination):
            state, complete = "同名内容冲突", False
        else:
            state, complete = "未安装", False
        results.append(f"{state} {entry.name}")
    return results, complete


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("check", help="检查目录、元数据与技能依赖")
    for command in ("install", "status", "uninstall"):
        subparser = commands.add_parser(command)
        subparser.add_argument("--target-dir", type=Path, default=Path.home() / ".agents" / "skills")
    args = parser.parse_args(argv)
    try:
        version, entries = load_catalog()
        if args.command == "check":
            print(f"目录检查通过：v{version}，{len(entries)} 个条目")
            return 0
        if args.command == "status":
            messages, complete = status(entries, args.target_dir)
            print("\n".join(messages))
            return 0 if complete else 1
        action = install if args.command == "install" else uninstall
        print("\n".join(action(entries, args.target_dir)))
        return 0
    except (ConfigurationError, OSError, ValueError) as exc:
        print(f"错误：{exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
