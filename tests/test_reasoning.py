"""验证主会话默认值、委派参数及做不到时的接手条件。"""

import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

from adapters.codex.install import ROOT
from adapters.codex.reasoning import SCENARIOS, choose_effort


class ReasoningTests(unittest.TestCase):
    levels = ["low", "medium", "high", "xhigh", "max", "ultra"]

    def test_default_applies_to_main_and_plan_without_pinning_children(self):
        config = (ROOT / ".codex/config.toml").read_text(encoding="utf-8")
        self.assertEqual(config.splitlines(), [
            'model_reasoning_effort = "xhigh"',
            'plan_mode_reasoning_effort = "xhigh"',
        ])

    def test_scenarios_and_installed_instructions_agree(self):
        expected = {"lookup": "medium", "routine": "high", "complex": "xhigh",
                    "deep": "max", "parallel": "ultra"}
        self.assertEqual(SCENARIOS, expected)
        policy = (ROOT / "references/reasoning.md").read_text(encoding="utf-8")
        table = re.findall(r"^\| `(\w+)` \| .*? \| `(\w+)` \|$", policy, re.M)
        self.assertEqual(dict(table), expected)
        for scenario, effort in expected.items():
            with self.subTest(scenario=scenario):
                self.assertEqual(choose_effort(scenario, self.levels), effort)

    def test_risk_wins_over_surface_simplicity(self):
        for scenario in ("lookup", "routine", "complex"):
            self.assertEqual(choose_effort(scenario, self.levels, high_risk=True), "xhigh")
        self.assertEqual(choose_effort("deep", self.levels, high_risk=True), "max")

    def test_escalation_respects_new_evidence_and_never_enables_parallelism(self):
        self.assertEqual(choose_effort("lookup", self.levels, escalate_from="medium"), "high")
        self.assertEqual(choose_effort("complex", self.levels, escalate_from="medium"), "xhigh")
        self.assertEqual(choose_effort("routine", self.levels, escalate_from="xhigh"), "max")
        for previous in ("max", "ultra", "unknown"):
            self.assertIsNone(choose_effort("complex", self.levels, escalate_from=previous))

    def test_sparse_capabilities_never_round_down(self):
        self.assertEqual(choose_effort("routine", ["max", "low", "xhigh"]), "xhigh")
        self.assertIsNone(choose_effort("complex", ["high", "ultra"]))
        self.assertIsNone(choose_effort("parallel", ["max"]))
        self.assertIsNone(choose_effort("lookup", []))

    def test_explicit_choice_is_never_silently_replaced(self):
        self.assertEqual(choose_effort("lookup", self.levels, requested="high"), "high")
        self.assertIsNone(choose_effort("routine", ["xhigh"], requested="high"))
        self.assertIsNone(choose_effort("deep", self.levels, requested="ultra"))
        self.assertIsNone(choose_effort("routine", self.levels, requested="high", escalate_from="high"))
        self.assertIsNone(choose_effort("parallel", self.levels, escalate_from="ultra"))

    def test_cli_from_target_project_only_emits_creation_argument_or_handoff(self):
        script = ROOT / "adapters/codex/reasoning.py"
        with tempfile.TemporaryDirectory() as project:
            for args, expected in [
                (["routine", "--supported", "medium", "high", "xhigh", "--high-risk"],
                 {"reasoning_effort": "xhigh"}),
                (["lookup", "--supported", "high", "--escalate-from", "high"],
                 {"action": "main"}),
                (["complex", "--supported"], {"action": "main"}),
            ]:
                result = subprocess.run([sys.executable, str(script), *args], cwd=project,
                                        capture_output=True, encoding="utf-8", timeout=15, check=True)
                self.assertEqual(json.loads(result.stdout), expected)
            self.assertEqual(list(Path(project).iterdir()), [])
