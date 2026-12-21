"""Exercise migration against isolated user directories, never real skills."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from adapters.codex import install as installer
from adapters.codex import migrate


class MigrationTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.base = Path(self.temporary.name).resolve()
        self.root = self.base / "repository"
        shutil.copytree(installer.ROOT, self.root, ignore=shutil.ignore_patterns(".git", "__pycache__"))
        self.target = self.base / "user skills"
        self.target.mkdir()
        self.old = self.target / "product-lead"
        self.old.mkdir()
        (self.old / "SKILL.md").write_text("original user skill\n")
        (self.old / "extra.txt").write_text("preserve all files")
        self.backup = self.base / "private backup"
        self.unrelated = self.target / "unrelated"
        self.unrelated.mkdir()
        (self.unrelated / "keep").write_text("untouched")

    def plan(self):
        return migrate.plan(self.root, self.target)

    def test_plan_is_read_only(self):
        before = migrate.fingerprint(self.target)
        result = self.plan()
        self.assertEqual(migrate.fingerprint(self.target), before)
        self.assertEqual([a["name"] for a in result["aliases"]], ["product-lead"])
        self.assertFalse(self.backup.exists())

    def test_cli_plan_cannot_write_inside_skill_directory(self):
        before = migrate.fingerprint(self.old)
        result = subprocess.run(
            [sys.executable, str(installer.ROOT / "adapters/codex/migrate.py"),
             "plan", "--target-dir", str(self.target),
             "--output", str(self.old / "plan.json")],
            capture_output=True, encoding="utf-8", timeout=15,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(migrate.fingerprint(self.old), before)

    def test_apply_links_alias_backup_and_rollback(self):
        original = migrate.fingerprint(self.old)
        result = migrate.apply(self.plan(), self.backup, self.root)
        self.assertEqual(result["status"], "applied")
        self.assertEqual(migrate.fingerprint(self.backup / "originals" / "product-lead"), original)
        self.assertIn("allow_implicit_invocation: false", (self.old / "agents/openai.yaml").read_text(encoding="utf-8"))
        self.assertEqual((self.target / "se-product-owner").resolve(), self.root / "roles/product-owner")
        self.assertIn("se-product-owner", (self.old / "SKILL.md").read_text(encoding="utf-8"))
        self.assertEqual((self.unrelated / "keep").read_text(), "untouched")
        self.assertTrue(installer.status(installer.load_catalog(self.root)[1], self.target)[1])
        migrate.rollback(self.backup, self.root)
        self.assertEqual(migrate.fingerprint(self.old), original)
        self.assertFalse((self.target / "se-product-owner").exists())
        self.assertEqual((self.unrelated / "keep").read_text(), "untouched")
        self.assertEqual(migrate.rollback(self.backup, self.root)["status"], "rolled_back")

    def test_existing_canonical_links_survive_rollback(self):
        entries = installer.load_catalog(self.root)[1]
        installer.install(entries[:1], self.target)
        kept = self.target / entries[0].name
        migrate.apply(self.plan(), self.backup, self.root)
        migrate.rollback(self.backup, self.root)
        self.assertEqual(kept.resolve(), entries[0].source)

    def test_conflict_prevents_all_mutations(self):
        conflict = self.target / "se-product-owner"
        conflict.mkdir()
        with self.assertRaises(installer.ConfigurationError):
            self.plan()
        self.assertEqual((self.old / "extra.txt").read_text(), "preserve all files")
        self.assertFalse(self.backup.exists())

    def test_changed_legacy_or_source_rejects_stale_plan(self):
        stale = self.plan()
        (self.old / "extra.txt").write_text("changed after planning")
        with self.assertRaisesRegex(installer.ConfigurationError, "变化"):
            migrate.apply(stale, self.backup, self.root)
        fresh = self.plan()
        source = self.root / "roles/product-owner/SKILL.md"
        source.write_text(source.read_text(encoding="utf-8") + "\nupdated source\n", encoding="utf-8")
        with self.assertRaisesRegex(installer.ConfigurationError, "变化"):
            migrate.apply(fresh, self.backup, self.root)
        self.assertFalse(self.backup.exists())

    def test_link_in_legacy_is_not_followed_or_moved(self):
        outside = self.base / "private data"
        outside.mkdir()
        (outside / "keep").write_text("do not read or copy")
        installer.create_link(self.old / "external", outside)
        with self.assertRaises(installer.ConfigurationError):
            self.plan()
        self.assertEqual((outside / "keep").read_text(), "do not read or copy")

    def test_linked_legacy_root_is_not_migrated(self):
        outside = self.base / "unrelated"
        self.old.rename(outside)
        installer.create_link(self.old, outside)
        with self.assertRaises(installer.ConfigurationError):
            self.plan()
        self.assertEqual(self.old.resolve(), outside)
        self.assertEqual((outside / "extra.txt").read_text(), "preserve all files")

    def test_failure_restores_old_content_and_new_links(self):
        original = migrate.fingerprint(self.old)
        original_replace = Path.rename
        def fail_on_alias(path, target):
            if path.parent.name == "prepared" and path.name == "product-lead":
                raise OSError("simulated alias failure")
            return original_replace(path, target)
        with patch.object(Path, "rename", fail_on_alias):
            with self.assertRaisesRegex(OSError, "simulated"):
                migrate.apply(self.plan(), self.backup, self.root)
        self.assertEqual(migrate.fingerprint(self.old), original)
        self.assertFalse((self.target / "se-product-owner").exists())
        self.assertEqual(json.loads((self.backup / "manifest.json").read_text(encoding="utf-8"))["status"], "rolled_back")

    def test_rollback_does_not_overwrite_later_edits(self):
        migrate.apply(self.plan(), self.backup, self.root)
        (self.old / "SKILL.md").write_text("later edit")
        with self.assertRaises(installer.ConfigurationError):
            migrate.rollback(self.backup, self.root)
        self.assertEqual((self.old / "SKILL.md").read_text(), "later edit")
        self.assertTrue((self.backup / "originals/product-lead/SKILL.md").exists())

    def test_interrupted_rollback_can_resume(self):
        original = migrate.fingerprint(self.old)
        migrate.apply(self.plan(), self.backup, self.root)
        actual_rename = Path.rename
        def interrupt_after_alias_move(path, target):
            result = actual_rename(path, target)
            if path == self.old:
                raise KeyboardInterrupt("interrupted after atomic alias move")
            return result
        with patch.object(Path, "rename", interrupt_after_alias_move):
            with self.assertRaises(KeyboardInterrupt):
                migrate.rollback(self.backup, self.root)
        migrate.rollback(self.backup, self.root)
        self.assertEqual(migrate.fingerprint(self.old), original)
        self.assertFalse((self.target / "se-product-owner").exists())

    def test_rollback_does_not_leave_a_partially_deleted_live_alias(self):
        original = migrate.fingerprint(self.old)
        migrate.apply(self.plan(), self.backup, self.root)
        actual_rmtree = shutil.rmtree
        def partial_delete_then_interrupt(path, *args, **kwargs):
            if Path(path) == self.old:
                (self.old / "SKILL.md").unlink()
                raise KeyboardInterrupt("interrupted directory deletion")
            return actual_rmtree(path, *args, **kwargs)
        with patch.object(shutil, "rmtree", partial_delete_then_interrupt):
            try:
                migrate.rollback(self.backup, self.root)
            except KeyboardInterrupt:
                pass
        migrate.rollback(self.backup, self.root)
        self.assertEqual(migrate.fingerprint(self.old), original)

    def test_replanning_after_apply_is_noop(self):
        migrate.apply(self.plan(), self.backup, self.root)
        repeat = self.plan()
        self.assertFalse(repeat["aliases"])
        self.assertFalse(repeat["create_links"])
        untouched = self.base / "unneeded backup"
        self.assertEqual(migrate.apply(repeat, untouched, self.root)["status"], "no_changes")
        self.assertFalse(untouched.exists())

    def test_forged_alias_or_backup_inside_target_is_rejected(self):
        forged = self.plan()
        forged["aliases"][0]["name"] = "../outside"
        with self.assertRaises(installer.ConfigurationError):
            migrate.apply(forged, self.backup, self.root)
        with self.assertRaises(installer.ConfigurationError):
            migrate.apply(self.plan(), self.target / "backup", self.root)

    def test_combined_entry_preserves_all_replacements(self):
        names = ("se-review-code", "se-design-test-strategy")
        with patch.dict(migrate.ALIASES, {"legacy-check": names}):
            content = migrate.alias_files("legacy-check")["SKILL.md"]
        for name in names:
            self.assertIn(f"../{name}/SKILL.md", content)


if __name__ == "__main__":
    unittest.main()
