#!/usr/bin/env python3
"""Install shared Agent Skills with Windows junctions or POSIX symlinks."""

from __future__ import annotations

import argparse
from contextlib import contextmanager
from dataclasses import dataclass
import json
import os
from pathlib import Path
import re
import stat
import sys


ROOT = Path(__file__).resolve().parents[1]
EXTENSIONS_ROOT = ROOT / "extensions"
IDENTIFIER_PATTERN = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
HOST_PRESETS = ("agents", "codex", "claude")


class ConfigurationError(ValueError):
    """An invalid catalog or an installation conflict."""


@dataclass(frozen=True)
class Entry:
    name: str
    kind: str
    source: Path
    requires: tuple[str, ...]


def resolve_target_dir(host: str = "agents", target_dir: Path | None = None) -> Path:
    if target_dir is not None:
        return target_dir
    if host in ("agents", "codex"):
        return Path.home() / ".agents" / "skills"
    if host == "claude":
        return Path.home() / ".claude" / "skills"
    raise ConfigurationError(f"不支持的宿主预设：{host}")


def load_catalog(root: Path = ROOT, *, extension: bool = False) -> tuple[str, list[Entry]]:
    root = root.resolve()
    data = json.loads((root / "catalog.json").read_text(encoding="utf-8"))
    if not isinstance(data, dict) or data.get("format_version") != 1:
        raise ConfigurationError("catalog.json 的 format_version 必须为 1")
    if extension:
        identifier = data.get("extension")
        if not isinstance(identifier, str) or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", identifier):
            raise ConfigurationError("扩展清单需要独立的 extension 标识")
    elif "extension" in data:
        raise ConfigurationError("核心目录不能登记扩展包")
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


def resolve_extension_dir(spec: Path) -> Path:
    if (
        not spec.is_absolute()
        and len(spec.parts) == 1
        and IDENTIFIER_PATTERN.fullmatch(spec.name)
        and (EXTENSIONS_ROOT / spec.name).is_dir()
    ):
        return (EXTENSIONS_ROOT / spec.name).resolve()
    return spec.expanduser().resolve()


def is_builtin_extension(directory: Path) -> bool:
    return directory.parent == EXTENSIONS_ROOT and directory.is_dir()


def list_builtin_extensions() -> list[Path]:
    if not EXTENSIONS_ROOT.is_dir():
        return []
    return sorted(
        path for path in EXTENSIONS_ROOT.iterdir()
        if path.is_dir() and (path / "catalog.json").is_file()
    )


def load_extension(directory: Path, *, for_uninstall: bool = False) -> tuple[str, list[Entry]]:
    directory = resolve_extension_dir(directory)
    if ROOT.is_relative_to(directory):
        raise ConfigurationError("扩展必须位于独立目录或仓库的 extensions/<name> 下")
    if directory.is_relative_to(ROOT) and not is_builtin_extension(directory):
        raise ConfigurationError("仓库内扩展必须位于 extensions/<name> 目录")
    version, entries = load_catalog(directory, extension=True)
    if is_builtin_extension(directory):
        declared = json.loads((directory / "catalog.json").read_text(encoding="utf-8")).get("extension")
        if declared != directory.name:
            raise ConfigurationError(f"内置扩展目录名与 extension 标识不一致：{directory.name} != {declared}")
    # A later core can adopt an installed name. Uninstall still checks link ownership.
    reserved = set() if for_uninstall else {entry.name for entry in load_catalog()[1]}
    for entry in entries:
        if entry.name in reserved:
            raise ConfigurationError(f"扩展与核心入口重名：{entry.name}")
        if not (entry.source / "SKILL.md").resolve(strict=True).is_relative_to(directory):
            raise ConfigurationError(f"入口文件超出扩展目录：{entry.name}")
        optional_meta = entry.source / "agents" / "openai.yaml"
        if optional_meta.exists() and not optional_meta.resolve(strict=True).is_relative_to(directory):
            raise ConfigurationError(f"入口文件超出扩展目录：{entry.name}")
    return version, entries


def is_junction(path: Path) -> bool:
    # Path.is_junction() is only available from Python 3.12.
    if os.name != "nt":
        return False
    try:
        return path.lstat().st_reparse_tag == stat.IO_REPARSE_TAG_MOUNT_POINT
    except FileNotFoundError:
        return False


def create_link(destination: Path, source: Path) -> None:
    if os.name != "nt":
        destination.symlink_to(source, target_is_directory=True)
        return
    # Junctions work without SeCreateSymbolicLinkPrivilege or Developer Mode.
    try:
        from _winapi import CreateJunction
    except ImportError as exc:
        raise ConfigurationError("Windows 原生安装需要支持目录联接的 CPython 3.10+") from exc
    if source.drive.startswith("\\\\"):
        raise ConfigurationError("Windows 目录联接需要本地磁盘上的仓库")
    CreateJunction(str(source), str(destination))


def owned_link(destination: Path, source: Path) -> bool:
    if not (destination.is_symlink() or is_junction(destination)):
        return False
    raw = os.readlink(destination)
    if os.name == "nt" and raw.startswith("\\\\?\\"):
        # readlink() returns the substitute path, including the Win32 prefix.
        raw = "\\\\" + raw[8:] if raw.startswith("\\\\?\\UNC\\") else raw[4:]
    link = Path(raw)
    if not link.is_absolute():
        link = destination.parent / link
    # Compare link destinations lexically so broken foreign links stay untouched.
    return Path(os.path.abspath(link)) == source


def remove_owned_link(destination: Path, source: Path) -> bool:
    if not owned_link(destination, source):
        return False
    if is_junction(destination):
        destination.rmdir()
    else:
        destination.unlink()
    return True


@contextmanager
def target_lock(target: Path):
    # Close releases the lock. Keep the file so all writers lock the same object.
    with (target / ".engineering-agents.lock").open("a+b") as handle:
        if os.name == "nt":
            import msvcrt

            handle.seek(0)
            msvcrt.locking(handle.fileno(), msvcrt.LK_LOCK, 1)
        else:
            import fcntl

            fcntl.flock(handle, fcntl.LOCK_EX)
        yield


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
                create_link(destination, entry.source)
                created.append((destination, entry.source))
                results.append(f"已创建 {entry.name} -> {entry.source}")
        except BaseException:
            for destination, source in reversed(created):
                remove_owned_link(destination, source)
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
            if remove_owned_link(destination, entry.source):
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


def configure_cli_output() -> None:
    # Redirected Windows streams otherwise use a locale code page such as 1252.
    if os.name == "nt":
        for stream in (sys.stdout, sys.stderr):
            if not stream.isatty():
                stream.reconfigure(encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    package = argparse.ArgumentParser(add_help=False)
    package.add_argument("--extension", type=Path, help="仅操作指定内置扩展名或独立扩展包目录")
    commands.add_parser("check", parents=[package], help="检查目录、元数据与技能依赖")
    for command in ("install", "status", "uninstall"):
        subparser = commands.add_parser(command, parents=[package])
        subparser.add_argument(
            "--host",
            choices=HOST_PRESETS,
            default="agents",
            help="目标宿主默认技能目录预设（显式指定 --target-dir 时以 --target-dir 为准）",
        )
        subparser.add_argument("--target-dir", type=Path, default=None, help="自定义安装目录")
    args = parser.parse_args(argv)
    try:
        if args.extension:
            version, entries = load_extension(args.extension, for_uninstall=args.command == "uninstall")
        else:
            version, entries = load_catalog()
        target_dir = None
        if args.command != "check":
            target_dir = resolve_target_dir(args.host, args.target_dir)
        if args.extension and target_dir is not None:
            target = target_dir.expanduser().resolve()
            source = resolve_extension_dir(args.extension)
            if target.is_relative_to(source) or source.is_relative_to(target):
                raise ConfigurationError("扩展目录和安装目录必须互相独立")
        if args.command == "check":
            print(f"目录检查通过：v{version}，{len(entries)} 个条目")
            return 0
        if args.command == "status":
            messages, complete = status(entries, target_dir)
            print("\n".join(messages))
            return 0 if complete else 1
        action = install if args.command == "install" else uninstall
        print("\n".join(action(entries, target_dir)))
        return 0
    except (ConfigurationError, OSError, ValueError) as exc:
        print(f"错误：{exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    configure_cli_output()
    sys.exit(main())
