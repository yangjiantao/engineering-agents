"""Check the opt-in package interface with isolated catalogs."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from adapters import install


class ExtensionTests(unittest.TestCase):
    def setUp(self):
        workspace = tempfile.TemporaryDirectory()
        self.addCleanup(workspace.cleanup)
        self.base = Path(workspace.name).resolve()
        self.target = self.base / "local skills"
        self.package = self.base / "external package"
        self.name = "se-example"
        self.create_package(self.name)

    def create_package(self, name):
        source = self.package / "skills" / "example"
        (source / "agents").mkdir(parents=True, exist_ok=True)
        (source / "SKILL.md").write_text(
            f"---\nname: {name}\ndescription: Example\n---\n", encoding="utf-8"
        )
        (source / "agents/openai.yaml").write_text("interface: {}\n", encoding="utf-8")
        entry = dict(name=name, kind="skill", path="skills/example", requires=[])
        catalog = dict(format_version=1, extension="example", version="1.0.0", entries=[entry])
        (self.package / "catalog.json").write_text(json.dumps(catalog), encoding="utf-8")

    def cli(self, action, expected=0):
        args = [sys.executable, str(Path(install.__file__)), action, "--extension", str(self.package)]
        if action != "check":
            args += ["--target-dir", str(self.target)]
        result = subprocess.run(args, cwd=self.base, capture_output=True, encoding="utf-8")
        self.assertEqual(result.returncode, expected, result.stderr)

    def test_package_and_core_have_separate_lifetimes(self):
        self.cli("check")
        self.cli("status", 1)
        self.assertFalse(self.target.exists())
        core = install.load_catalog()[1]
        install.install(core, self.target)
        self.assertFalse((self.target / self.name).exists())
        self.cli("install")
        self.cli("install")
        self.cli("status")
        self.cli("uninstall")
        self.assertTrue(install.status(core, self.target)[1])
        self.cli("install")
        install.uninstall(core, self.target)
        self.cli("status")
        self.cli("uninstall")
        self.cli("status", 1)

    def test_core_name_is_reserved_even_before_install(self):
        self.create_package(install.load_catalog()[1][0].name)
        self.cli("install", 1)
        self.assertFalse(self.target.exists())

    def test_retire_an_extension_after_core_adopts_its_name(self):
        core = install.load_catalog()[1]
        self.create_package(core[0].name)
        # Model a package installed before this name was added to the core.
        previous = install.load_catalog(self.package, extension=True)[1]
        install.install(previous, self.target)
        with self.assertRaises(install.ConfigurationError):
            install.install(core, self.target)
        self.cli("check", 1)
        self.cli("uninstall")
        self.assertFalse((self.target / core[0].name).exists())
        install.install(core, self.target)
        self.cli("uninstall")
        self.assertTrue(install.status(core, self.target)[1])

    def test_only_valid_extension_locations_are_accepted(self):
        with self.assertRaises(install.ConfigurationError):
            install.load_extension(install.ROOT)
        with self.assertRaises(install.ConfigurationError):
            install.load_extension(install.EXTENSIONS_ROOT)
        with self.assertRaises(install.ConfigurationError):
            install.load_extension(install.ROOT / "skills")
        with self.assertRaises(install.ConfigurationError):
            install.load_catalog(self.package)
        self.target = self.package / "nested"
        self.cli("install", 1)
        self.assertFalse(self.target.exists())

    def test_builtin_extensions_install_and_resolve_shared_runtime(self):
        packages = install.list_builtin_extensions()
        self.assertTrue(packages)
        runtime = (install.ROOT / "references/runtime.md").resolve()
        for package in packages:
            with self.subTest(extension=package.name):
                version, entries = install.load_extension(Path(package.name))
                self.assertTrue(version)
                self.assertTrue(entries)
                target = self.base / f"skills-{package.name}"
                install.install(entries, target)
                self.assertTrue(install.status(entries, target)[1])
                for entry in entries:
                    entry_file = (target / entry.name / "SKILL.md").resolve(strict=True)
                    content = entry_file.read_text(encoding="utf-8")
                    self.assertIn("../../../../references/runtime.md", content)
                    self.assertEqual((entry_file.parent / "../../../../references/runtime.md").resolve(), runtime)
                install.uninstall(entries, target)
                self.assertFalse(install.status(entries, target)[1])

    def test_extension_without_openai_yaml_is_valid(self):
        (self.package / "skills" / "example" / "agents" / "openai.yaml").unlink()
        self.cli("check")
        self.cli("install")
        self.cli("status")
        self.cli("uninstall")

    def test_other_content_is_preserved(self):
        self.target.mkdir()
        marker = self.target / self.name
        marker.write_text("keep", encoding="utf-8")
        self.cli("install", 1)
        self.cli("uninstall")
        self.assertEqual(marker.read_text(encoding="utf-8"), "keep")
