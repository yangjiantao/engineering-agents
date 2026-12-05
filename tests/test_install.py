"""Regression coverage for installation boundaries and shared updates."""

import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from adapters.codex import install as installer


class SharedRepositoryTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.base = Path(self.temporary.name).resolve()
        self.root = self.base / "shared repository"
        self.root.mkdir()
        shutil.copy2(installer.ROOT / "catalog.json", self.root)
        for directory in ("roles", "skills"):
            shutil.copytree(installer.ROOT / directory, self.root / directory)
        self.target = self.base / "user skills"
        self.version, self.entries = installer.load_catalog(self.root)

    def change_catalog(self, change):
        path = self.root / "catalog.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        change(data)
        path.write_text(json.dumps(data), encoding="utf-8")

    def test_roles_cover_shared_skills(self):
        roles = [entry for entry in self.entries if entry.kind == "role"]
        skills = {entry.name for entry in self.entries if entry.kind == "skill"}
        referenced = {name for role in roles for name in role.requires}
        self.assertEqual(referenced, skills)
        self.assertTrue(all(role.requires for role in roles))

    def test_upgrade_adds_entries_without_replacing_existing_links(self):
        previous_entries = self.entries[:3]
        installer.install(previous_entries, self.target)
        previous_inodes = {
            entry.name: (self.target / entry.name).lstat().st_ino
            for entry in previous_entries
        }
        installer.install(self.entries, self.target)
        self.assertTrue(installer.status(self.entries, self.target)[1])
        for entry in previous_entries:
            self.assertEqual(
                (self.target / entry.name).lstat().st_ino,
                previous_inodes[entry.name],
            )

    def test_installs_links_and_is_idempotent(self):
        installer.install(self.entries, self.target)
        first_links = {entry.name: (self.target / entry.name).lstat().st_ino for entry in self.entries}
        installer.install(self.entries, self.target)
        for entry in self.entries:
            link = self.target / entry.name
            self.assertTrue(link.is_symlink())
            self.assertEqual(link.resolve(), entry.source)
            self.assertEqual(link.lstat().st_ino, first_links[entry.name])
        self.assertTrue(installer.status(self.entries, self.target)[1])

    def test_conflicting_file_prevents_partial_installation(self):
        self.target.mkdir()
        conflict = self.target / self.entries[1].name
        conflict.write_text("existing user content", encoding="utf-8")
        with self.assertRaises(installer.ConfigurationError):
            installer.install(self.entries, self.target)
        self.assertEqual(conflict.read_text(encoding="utf-8"), "existing user content")
        for entry in (self.entries[0], self.entries[2]):
            self.assertFalse(os.path.lexists(self.target / entry.name))

    def test_conflicting_directory_is_preserved(self):
        conflict = self.target / self.entries[0].name
        conflict.mkdir(parents=True)
        sentinel = conflict / "user.md"
        sentinel.write_text("keep", encoding="utf-8")
        with self.assertRaises(installer.ConfigurationError):
            installer.install(self.entries, self.target)
        self.assertEqual(sentinel.read_text(encoding="utf-8"), "keep")

    def test_broken_foreign_link_is_a_conflict(self):
        self.target.mkdir()
        conflict = self.target / self.entries[1].name
        foreign = self.base / "missing repository"
        conflict.symlink_to(foreign, target_is_directory=True)
        with self.assertRaises(installer.ConfigurationError):
            installer.install(self.entries, self.target)
        self.assertEqual(os.readlink(conflict), str(foreign))
        self.assertFalse(os.path.lexists(self.target / self.entries[0].name))

    def test_failure_rolls_back_new_links_and_preserves_existing_link(self):
        self.target.mkdir()
        existing = self.target / self.entries[0].name
        existing.symlink_to(self.entries[0].source, target_is_directory=True)
        original = Path.symlink_to

        def fail_on_last(path, source, target_is_directory=False):
            if path.name == self.entries[-1].name:
                raise OSError("simulated symlink failure")
            return original(path, source, target_is_directory=target_is_directory)

        with patch.object(Path, "symlink_to", fail_on_last):
            with self.assertRaisesRegex(OSError, "simulated"):
                installer.install(self.entries, self.target)
        self.assertEqual(existing.resolve(), self.entries[0].source)
        for entry in self.entries[1:]:
            self.assertFalse(os.path.lexists(self.target / entry.name))

    def test_uninstall_preserves_foreign_and_unrelated_content(self):
        installer.install(self.entries, self.target)
        replaced = self.target / self.entries[1].name
        replaced.unlink()
        foreign = self.base / "another skill"
        foreign.mkdir()
        replaced.symlink_to(foreign, target_is_directory=True)
        unrelated = self.target / "my-skill"
        unrelated.mkdir()
        installer.uninstall(self.entries, self.target)
        self.assertTrue(unrelated.is_dir())
        self.assertEqual(replaced.resolve(), foreign)
        for entry in (self.entries[0], self.entries[2]):
            self.assertFalse(os.path.lexists(self.target / entry.name))
        installer.uninstall(self.entries, self.target)
        self.assertEqual(replaced.resolve(), foreign)

    def test_shared_content_update_is_visible_without_reinstall(self):
        second_target = self.base / "second client skills"
        installer.install(self.entries, self.target)
        installer.install(self.entries, second_target)
        role = self.entries[0]
        source = role.source / "SKILL.md"
        updated = source.read_text(encoding="utf-8") + "\n更新后的共同约定。\n"
        source.write_text(updated, encoding="utf-8")
        for target in (self.target, second_target):
            self.assertEqual((target / role.name / "SKILL.md").read_text(encoding="utf-8"), updated)

    def test_status_and_uninstall_do_not_create_missing_directory(self):
        self.assertFalse(installer.status(self.entries, self.target)[1])
        installer.uninstall(self.entries, self.target)
        self.assertFalse(self.target.exists())

    def test_rejects_missing_dependency(self):
        self.change_catalog(lambda data: data["entries"][0]["requires"].append("se-missing"))
        with self.assertRaisesRegex(installer.ConfigurationError, "不存在的依赖"):
            installer.load_catalog(self.root)

    def test_rejects_dependency_cycle(self):
        self.change_catalog(lambda data: data["entries"][1]["requires"].append(data["entries"][0]["name"]))
        with self.assertRaisesRegex(installer.ConfigurationError, "循环"):
            installer.load_catalog(self.root)

    def test_rejects_source_outside_repository(self):
        self.change_catalog(lambda data: data["entries"][0].update(path=".."))
        with self.assertRaisesRegex(installer.ConfigurationError, "超出仓库"):
            installer.load_catalog(self.root)

    def test_rejects_source_symlink_outside_repository(self):
        directory = self.entries[0].source
        shutil.rmtree(directory)
        directory.symlink_to(self.base, target_is_directory=True)
        with self.assertRaisesRegex(installer.ConfigurationError, "超出仓库"):
            installer.load_catalog(self.root)

    def test_rejects_duplicate_names(self):
        self.change_catalog(lambda data: data["entries"].append(data["entries"][0].copy()))
        with self.assertRaisesRegex(installer.ConfigurationError, "标识重复"):
            installer.load_catalog(self.root)

    def test_rejects_name_mismatch(self):
        path = self.entries[0].source / "SKILL.md"
        path.write_text(path.read_text(encoding="utf-8").replace("name: se-technical-lead", "name: se-wrong"), encoding="utf-8")
        with self.assertRaisesRegex(installer.ConfigurationError, "不一致"):
            installer.load_catalog(self.root)

    def test_cli_works_from_another_directory(self):
        script = installer.ROOT / "adapters" / "codex" / "install.py"
        for command in ("install", "status", "uninstall"):
            result = subprocess.run(
                [sys.executable, str(script), command, "--target-dir", str(self.target)],
                cwd=self.base, capture_output=True, text=True, timeout=15,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
        self.assertFalse(any((self.target / entry.name).is_symlink() for entry in self.entries))

    @unittest.skipUnless(sys.platform in ("linux", "darwin"), "POSIX file locking")
    def test_concurrent_installs_complete_without_conflicts(self):
        script = installer.ROOT / "adapters" / "codex" / "install.py"
        command = [sys.executable, str(script), "install", "--target-dir", str(self.target)]
        processes = [subprocess.Popen(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True) for _ in range(2)]
        try:
            for process in processes:
                stdout, stderr = process.communicate(timeout=15)
                self.assertEqual(process.returncode, 0, stdout + stderr)
        finally:
            for process in processes:
                if process.poll() is None:
                    process.kill()
                    process.communicate()
        _, actual_entries = installer.load_catalog()
        self.assertTrue(installer.status(actual_entries, self.target)[1])


if __name__ == "__main__":
    unittest.main()
