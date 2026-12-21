#!/usr/bin/env python3
"""Reviewable migration of known legacy skill directories; no network or app actions."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import sys

if __package__:
    from . import install as installer
else:
    import install as installer

ROOT = installer.ROOT
ConfigurationError = installer.ConfigurationError


ALIASES = {
    "product-lead": ("se-product-owner",),
    "technical-lead": ("se-technical-lead",),
    "art-designer": ("se-visual-designer",),
    "wechat-minigame-startup": ("se-wechat-minigame-startup",),
    "pandadoku-release": ("se-release-wechat", "se-release-android"),
    "pandadoku-aab-release": ("se-release-android",),
}


def _digest(records):
    return hashlib.sha256(json.dumps(sorted(records), ensure_ascii=False).encode()).hexdigest()


def _plain_items(directory: Path):
    """Reject links before descending, including junctions on Windows."""
    if directory.is_symlink() or installer.is_junction(directory) or not directory.is_dir():
        raise ConfigurationError(f"仅迁移已核对的普通目录：{directory.name}")
    for item in directory.iterdir():
        if item.is_symlink() or installer.is_junction(item):
            raise ConfigurationError(f"目录包含符号链接或目录联接，先核对来源：{item}")
        yield item
        if item.is_dir():
            yield from _plain_items(item)


def fingerprint(path: Path) -> str:
    """Hash all content and empty directories without following links."""
    records = []
    for item in _plain_items(path):
        relative = item.relative_to(path).as_posix()
        if item.is_dir():
            records.append((relative, "dir", ""))
        elif item.is_file():
            records.append((relative, "file", hashlib.sha256(item.read_bytes()).hexdigest()))
        else:
            raise ConfigurationError("技能包含不支持的文件类型")
    return _digest(records)


def _bundle_digest(files):
    directories = set()
    records = []
    for name, text in files.items():
        for parent in Path(name).parents:
            if str(parent) != ".":
                directories.add(parent.as_posix())
        records.append((name, "file", hashlib.sha256(text.encode()).hexdigest()))
    return _digest(records + [(name, "dir", "") for name in directories])


def alias_files(name):
    replacements = ALIASES[name]
    links = "、".join(f"[${item}](../{item}/SKILL.md)" for item in replacements)
    dual = ("旧入口曾编排双平台；先依据用户目标分别调用微信和 Android 技能，"
            "双平台请求须保留两个平台的范围，不得只交付微信。\n" if len(replacements) > 1 else "")
    return {
        "SKILL.md": f"""---
name: {name}
description: 旧名称的兼容入口，仅在显式调用时转入统一维护的角色或技能。
---

# 旧名称兼容入口

本入口不再保存独立工作流。读取 {links}，延续用户目标、当前上下文及已有授权。
{dual}
目标项目的业务配置、命令、验收及权限从其仓库和当前会话读取；旧名称不授予历史项目权限，也不要求切换到旧项目。
""",
        "agents/openai.yaml": f'''interface:
  display_name: "{name}（兼容入口）"
  short_description: "旧名称仅供显式调用，实际方法转入统一维护的工程角色与技能"
  default_prompt: "使用 ${name} 兼容入口，读取对应统一技能并处理本次任务。"
policy:
  allow_implicit_invocation: false
''',
    }


def source_digest(root):
    records = []
    for directory in ("roles", "skills", "references", "adapters"):
        base = root / directory
        for item in _plain_items(base):
            if "__pycache__" in item.parts or item.suffix == ".pyc":
                continue
            if item.is_file():
                records.append((item.relative_to(root).as_posix(), hashlib.sha256(item.read_bytes()).hexdigest()))
    records.append(("catalog.json", hashlib.sha256((root / "catalog.json").read_bytes()).hexdigest()))
    return _digest(records)


def plan(root: Path, target: Path):
    root, target = root.resolve(), target.expanduser().resolve()
    if target == root or target.is_relative_to(root) or root.is_relative_to(target):
        raise ConfigurationError("技能安装目录与维护源必须互相独立")
    version, entries = installer.load_catalog(root)
    create, keep = [], []
    for entry in entries:
        path = target / entry.name
        if installer.owned_link(path, entry.source):
            keep.append(entry.name)
        elif os.path.lexists(path):
            raise ConfigurationError(f"同名内容冲突，未修改：{entry.name}")
        else:
            create.append(entry.name)
    aliases = []
    names = {entry.name for entry in entries}
    for name, replacements in ALIASES.items():
        path = target / name
        if not os.path.lexists(path):
            continue
        if not set(replacements).issubset(names):
            raise ConfigurationError(f"兼容入口缺少对应技能：{name}")
        before = fingerprint(path)
        after = _bundle_digest(alias_files(name))
        if before != after:
            aliases.append({"name": name, "before": before, "after": after,
                            "replacements": list(replacements)})
    return {"schema_version": 1, "source_root": str(root), "version": version,
            "source_digest": source_digest(root), "target": str(target),
            "create_links": create, "keep_links": keep, "aliases": aliases}


def _save(backup, manifest):
    temporary = backup / "manifest.json.tmp"
    temporary.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    temporary.chmod(0o600)
    temporary.replace(backup / "manifest.json")


def _restore(backup, manifest, root):
    target = Path(manifest["plan"]["target"])
    entries = {entry.name: entry for entry in installer.load_catalog(root)[1]}
    aliases = manifest["plan"]["aliases"]
    # Check the entire rollback before modifying any current content.
    for record in aliases:
        name = record["name"]
        if name not in ALIASES or record["after"] != _bundle_digest(alias_files(name)):
            raise ConfigurationError("备份清单包含未知兼容入口")
        original, current = backup / "originals" / name, target / name
        discarded = backup / "discarded" / name
        if os.path.lexists(discarded) and fingerprint(discarded) != record["after"]:
            raise ConfigurationError("恢复暂存内容已变化，拒绝覆盖")
        if original.exists():
            if fingerprint(original) != record["before"]:
                raise ConfigurationError("原始备份已变化，拒绝恢复")
            if os.path.lexists(current) and fingerprint(current) != record["after"]:
                raise ConfigurationError(f"安装后内容已变化，未覆盖：{name}")
            if current.exists() and discarded.exists():
                raise ConfigurationError("恢复暂存与当前兼容入口同时存在，请核对事务")
        elif not current.exists() or fingerprint(current) != record["before"]:
            raise ConfigurationError(f"原始内容或备份缺失：{name}")
    for name in manifest["plan"]["create_links"]:
        if name not in entries:
            raise ConfigurationError("备份清单包含未知技能")
        path = target / name
        if os.path.lexists(path) and not installer.owned_link(path, entries[name].source):
            raise ConfigurationError(f"安装链接已被其他内容替换：{name}")
    (backup / "discarded").mkdir(mode=0o700, exist_ok=True)
    for record in reversed(aliases):
        original, current = backup / "originals" / record["name"], target / record["name"]
        if original.exists():
            if current.exists():
                current.rename(backup / "discarded" / record["name"])
            original.rename(current)
    for name in reversed(manifest["plan"]["create_links"]):
        path = target / name
        installer.remove_owned_link(path, entries[name].source)
    manifest["status"] = "rolled_back"
    _save(backup, manifest)
    return manifest


def apply(reviewed, backup: Path, root: Path = ROOT):
    root, backup = root.resolve(), backup.expanduser().absolute()
    if reviewed.get("schema_version") != 1 or reviewed.get("source_root") != str(root):
        raise ConfigurationError("迁移计划来源不匹配")
    target = Path(reviewed["target"])
    if backup.resolve().is_relative_to(target.resolve()) or backup.resolve().is_relative_to(root):
        raise ConfigurationError("备份必须位于安装目录和源码仓库之外")
    if plan(root, target) != reviewed:
        raise ConfigurationError("技能或维护源在计划后发生变化，请重新生成计划")
    if not reviewed["create_links"] and not reviewed["aliases"]:
        return {"status": "no_changes"}
    target.mkdir(parents=True, exist_ok=True)
    with installer.target_lock(target):
        if plan(root, target) != reviewed:
            raise ConfigurationError("技能或维护源发生变化，请重新生成计划")
        backup.mkdir(mode=0o700, parents=True, exist_ok=False)
        backup.chmod(0o700)
        (backup / "originals").mkdir(mode=0o700)
        (backup / "prepared").mkdir(mode=0o700)
        manifest = {"schema_version": 1, "status": "applying", "plan": reviewed}
        _save(backup, manifest)
        try:
            for record in reviewed["aliases"]:
                directory = backup / "prepared" / record["name"]
                directory.mkdir()
                for relative, content in alias_files(record["name"]).items():
                    path = directory / relative
                    path.parent.mkdir(parents=True, exist_ok=True)
                    # Fingerprints include line endings, including on Windows.
                    path.write_bytes(content.encode("utf-8"))
            entries = {entry.name: entry for entry in installer.load_catalog(root)[1]}
            for name in reviewed["create_links"]:
                installer.create_link(target / name, entries[name].source)
            for record in reviewed["aliases"]:
                name = record["name"]
                (target / name).rename(backup / "originals" / name)
                (backup / "prepared" / name).rename(target / name)
            manifest["status"] = "applied"
            _save(backup, manifest)
        except BaseException:
            _restore(backup, manifest, root)
            raise
    return manifest


def rollback(backup: Path, root: Path = ROOT):
    backup, root = backup.expanduser().resolve(), root.resolve()
    manifest = json.loads((backup / "manifest.json").read_text(encoding="utf-8"))
    if manifest.get("schema_version") != 1 or manifest["plan"]["source_root"] != str(root):
        raise ConfigurationError("备份清单来源不匹配")
    target = Path(manifest["plan"]["target"])
    if not target.is_dir():
        raise ConfigurationError("安装目录不存在")
    with installer.target_lock(target):
        return _restore(backup, manifest, root)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    p = commands.add_parser("plan", help="只读生成迁移计划，不修改技能目录")
    p.add_argument("--target-dir", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    p = commands.add_parser("apply", help="应用已核对的计划，并备份旧内容")
    p.add_argument("--plan", type=Path, required=True)
    p.add_argument("--backup-dir", type=Path, required=True)
    p = commands.add_parser("rollback", help="恢复备份；拒绝覆盖迁移后的其他修改")
    p.add_argument("--backup-dir", type=Path, required=True)
    args = parser.parse_args(argv)
    try:
        if args.command == "plan":
            result = plan(ROOT, args.target_dir)
            output = args.output.expanduser().absolute()
            if any(output.resolve().is_relative_to(directory.resolve())
                   for directory in (ROOT, Path(result["target"]))):
                raise ConfigurationError("计划输出必须位于技能目录和维护源之外，保持只读盘点")
            with output.open("x", encoding="utf-8") as handle:
                json.dump(result, handle, ensure_ascii=False, indent=2)
                handle.write("\n")
            output.chmod(0o600)
            print(f"计划已保存：{output}；新链接 {len(result['create_links'])}，旧入口 {len(result['aliases'])}")
        elif args.command == "apply":
            result = apply(json.loads(args.plan.read_text(encoding="utf-8")), args.backup_dir)
            print(f"迁移状态：{result['status']}；备份：{args.backup_dir}")
        else:
            result = rollback(args.backup_dir)
            print(f"恢复状态：{result['status']}")
        return 0
    except (ConfigurationError, OSError, ValueError, KeyError) as exc:
        print(f"错误：{exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    installer.configure_cli_output()
    sys.exit(main())
