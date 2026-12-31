"""验证主会话默认值及精简后的推理与反例评审规则契约。"""

import re
import unittest

from adapters.codex.install import ROOT


class ReasoningTests(unittest.TestCase):
    def test_default_applies_to_main_and_plan_without_pinning_children(self):
        config = (ROOT / ".codex/config.toml").read_text(encoding="utf-8")
        self.assertEqual(config.splitlines(), [
            'model_reasoning_effort = "xhigh"',
            'plan_mode_reasoning_effort = "xhigh"',
        ])

    def test_policy_table_and_counterexample_rules(self):
        expected = {
            "lookup": "medium",
            "routine": "high",
            "complex": "xhigh",
            "deep": "max",
            "parallel": "ultra",
        }
        policy = (ROOT / "references/reasoning.md").read_text(encoding="utf-8")
        table = re.findall(r"^\| `(\w+)` \| .*? \| `(\w+)` \|$", policy, re.M)
        self.assertEqual(dict(table), expected)
        self.assertNotIn("reasoning.py", policy)
        self.assertIn("高风险至少 `xhigh`", policy)
        self.assertIn('fork_turns="none"', policy)
        self.assertIn("独立评审待验", policy)


if __name__ == "__main__":
    unittest.main()
