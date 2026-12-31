"""Check cross-file contracts so role routing and source references cannot drift."""

import json
from pathlib import Path
import re
import tempfile
import unittest
from urllib.parse import urlsplit, unquote

from adapters.install import ROOT


class RepositoryContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
        cls.entries = {item["name"]: item for item in cls.catalog["entries"]}
        cls.roles = {name: item for name, item in cls.entries.items() if item["kind"] == "role"}
        cls.skills = {name: item for name, item in cls.entries.items() if item["kind"] == "skill"}
        cls.records = json.loads((ROOT / "references/library.json").read_text(encoding="utf-8"))["records"]
        registry = json.loads((ROOT / "evals/scenarios.json").read_text(encoding="utf-8"))
        cls.scenarios = registry["cases"]
        cls.execution_status = registry["execution_status"]

    def test_ownership_and_routing_agree(self):
        self.assertEqual(set(self.roles), {
            "se-product-owner", "se-technical-lead", "se-quality-engineer",
            "se-delivery-engineer", "se-visual-designer",
        })
        for name, item in self.skills.items():
            with self.subTest(skill=name):
                self.assertIn(item["owner"], self.roles)
                self.assertIn(name, self.roles[item["owner"]]["requires"])
        for name, item in self.roles.items():
            content = (ROOT / item["path"] / "SKILL.md").read_text(encoding="utf-8")
            for dependency in item["requires"]:
                with self.subTest(role=name, dependency=dependency):
                    self.assertIn(dependency, self.skills)
                    self.assertIn(dependency, content)

    def test_sources_have_scope_and_resolve_from_every_entry(self):
        identifiers = [item["id"] for item in self.records]
        self.assertEqual(len(identifiers), len(set(identifiers)))
        for record in self.records:
            with self.subTest(source=record["id"]):
                self.assertTrue(record["review_scope"].strip())
                self.assertIsInstance(record["full_text_reviewed"], bool)
                self.assertTrue(record["sources"])
                if record["full_text_reviewed"]:
                    self.assertTrue(record.get("chapter_review_record"), "Full review requires an evidence record")
                for source in record["sources"]:
                    self.assertEqual(urlsplit(source["url"]).scheme, "https")
                    self.assertTrue(source["scope"].strip())
        for name, item in self.entries.items():
            with self.subTest(entry=name):
                self.assertTrue(item["sources"])
                self.assertTrue(set(item["sources"]).issubset(identifiers))

    def test_collaborators_match_role_links(self):
        for name, role in self.roles.items():
            with self.subTest(role=name):
                collaborators = role.get("collaborators", [])
                self.assertEqual(len(collaborators), len(set(collaborators)))
                self.assertNotIn(name, collaborators)
                self.assertTrue(set(collaborators).issubset(self.roles))
                directory = ROOT / role["path"]
                content = (directory / "SKILL.md").read_text(encoding="utf-8")
                links = re.findall(r"\]\((\.\./[^/]+/SKILL\.md)\)", content)
                self.assertEqual(
                    {(directory / link).resolve() for link in links},
                    {ROOT / self.roles[other]["path"] / "SKILL.md" for other in collaborators},
                )

    def test_quick_start_examples_have_scenarios(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        cases = {case["id"]: case for case in self.scenarios}
        for scenario_id in ("S27", "S28", "S29"):
            case = cases[scenario_id]
            self.assertEqual(case["role"], "se-product-owner")
            self.assertIn(f"```text\n${case['role']} {case['prompt']}\n```", readme)

    def test_every_skill_and_role_has_an_evaluation_scenario(self):
        scenario_ids = [case["id"] for case in self.scenarios]
        self.assertEqual(len(scenario_ids), len(set(scenario_ids)))
        covered = set()
        roles = set()
        scopes = set()
        for case in self.scenarios:
            with self.subTest(scenario=case["id"]):
                scope = case.get("scope", "")
                self.assertTrue(
                    scope == "core" or scope.startswith("adapter:"),
                    f"Invalid scope: {scope!r}",
                )
                scopes.add(scope)
                self.assertIn(case["role"], self.roles)
                self.assertTrue(case["fixture"])
                self.assertTrue(case["checks"])
                self.assertIn(case["status"], ("not_run", "passed", "failed", "blocked"))
                for other in case.get("expected_roles", []):
                    self.assertIn(other, self.roles[case["role"]].get("collaborators", []))
                for skill in case["expected_skills"]:
                    self.assertIn(skill, self.roles[case["role"]]["requires"])
                    covered.add(skill)
                roles.add(case["role"])
        self.assertIn("core", scopes)
        self.assertIn("adapter:codex", scopes)
        self.assertEqual(covered, set(self.skills))
        self.assertEqual(roles, set(self.roles))

    def test_scenario_status_matches_evidence(self):
        executed = [case for case in self.scenarios if case["status"] != "not_run"]
        expected = "complete" if len(executed) == len(self.scenarios) else "partial"
        self.assertEqual(self.execution_status, expected if executed else "not_run")
        results = (ROOT / "evals/results").resolve()
        for case in executed:
            with self.subTest(scenario=case["id"]):
                self.assertTrue(case.get("evidence"), "Executed status requires evidence")
                path = (ROOT / case["evidence"]).resolve()
                self.assertTrue(path.is_relative_to(results) and path.is_file(), str(path))
                self.assertRegex(path.read_text(encoding="utf-8"), rf"\b{re.escape(case['id'])}\b")

    def test_local_markdown_file_links_exist(self):
        for file in ROOT.rglob("*.md"):
            if ".git" in file.parts:
                continue
            content = file.read_text(encoding="utf-8")
            for target in re.findall(r"\]\(([^)]+)\)", content):
                if "://" in target or target.startswith("#"):
                    continue
                path = unquote(target.split("#", 1)[0])
                with self.subTest(file=str(file.relative_to(ROOT)), target=target):
                    self.assertTrue((file.parent / path).is_file())

    def test_installed_entries_resolve_runtime_and_references(self):
        from adapters import install as installer

        _, entries = installer.load_catalog()
        shared = self.catalog["runtime"]
        runtime = ROOT / shared["instructions"]
        policy = ROOT / shared["reasoning"]
        hosts_guide = ROOT / shared["hosts_guide"]
        self.assertEqual(runtime, ROOT / "references/runtime.md")
        self.assertEqual(policy, ROOT / "references/reasoning.md")
        self.assertEqual(hosts_guide, ROOT / "adapters/hosts.md")
        self.assertNotIn("codex_selector", shared)
        self.assertNotIn("codex_defaults", shared)
        runtime_text = runtime.read_text(encoding="utf-8")
        self.assertIn(f"]({policy.name})", runtime_text)
        for heading in ("# 通用执行约定", "## 交付流程", "## 完成标准与验收收口"):
            self.assertIn(heading, runtime_text)
        self.assertTrue(shared["sources"])
        self.assertTrue(set(shared["sources"]).issubset({r["id"] for r in self.records}))
        self.assertTrue(hosts_guide.is_file())
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "client skills"
            installer.install(entries, target)
            for entry in entries:
                installed = target / entry.name
                entry_file = installed / "SKILL.md"
                content = entry_file.read_text(encoding="utf-8")
                # Windows collapses ".." before following a junction.
                base = entry_file.resolve(strict=True).parent
                self.assertEqual(base, entry.source)
                destinations = [
                    (base / unquote(link.split("#", 1)[0])).resolve()
                    for link in re.findall(r"\]\(([^)]+)\)", content)
                    if "://" not in link and not link.startswith("#")
                ]
                with self.subTest(entry=entry.name):
                    self.assertIn(runtime, destinations)
                    self.assertIn("链接真实路径", content)
                    if entry.name == "se-initialize-project":
                        self.assertIn(hosts_guide, destinations)
                    for destination in destinations:
                        self.assertTrue(destination.is_file(), str(destination))

    def test_core_methodology_is_tool_agnostic(self):
        forbidden = re.compile(
            r"codex|\bxhigh\b|\bultra\b|fork_turns|model_reasoning_effort|\.codex/config\.toml",
            re.I,
        )
        targets = [
            ROOT / "references/runtime.md",
            ROOT / "references/reasoning.md",
            *(ROOT / item["path"] / "SKILL.md" for item in self.entries.values()),
        ]
        for path in targets:
            with self.subTest(file=str(path.relative_to(ROOT))):
                self.assertIsNone(forbidden.search(path.read_text(encoding="utf-8")))

    def test_obsolete_files_and_boilerplate_removed(self):
        for obsolete in (
            ".codex/config.toml",
            "references/workflow.md",
            "references/definition-of-done.md",
            "adapters/codex/reasoning.py",
            "adapters/codex/migrate.py",
            "docs/local-migration.md",
        ):
            with self.subTest(obsolete=obsolete):
                self.assertFalse((ROOT / obsolete).exists())
        for name, item in self.skills.items():
            meta = (ROOT / item["path"] / "agents" / "openai.yaml").read_text(encoding="utf-8")
            with self.subTest(skill=name):
                self.assertNotIn("按具体任务执行并交付可验证结果", meta)


if __name__ == "__main__":
    unittest.main()
