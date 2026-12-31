"""验证通用推理与隔离反例评审规则及宿主适配映射契约。"""

import re
import unittest

from adapters.install import ROOT


class ReasoningTests(unittest.TestCase):
    def test_codex_config_template_moved_out_of_root(self):
        self.assertFalse((ROOT / ".codex/config.toml").exists())
        template = (ROOT / "adapters/codex/config.toml.example").read_text(encoding="utf-8")
        self.assertEqual(template.splitlines(), [
            'model_reasoning_effort = "xhigh"',
            'plan_mode_reasoning_effort = "xhigh"',
        ])

    def test_generic_policy_table_and_isolated_review_rules(self):
        expected = {
            "lookup": "standard",
            "routine": "high",
            "complex": "high+",
            "deep": "deep",
            "parallel": "parallel-high",
        }
        policy = (ROOT / "references/reasoning.md").read_text(encoding="utf-8")
        table = re.findall(r"^\| `(\w+)` \| .*? \| `([^`]+)` \|$", policy, re.M)
        self.assertEqual(dict(table), expected)
        self.assertIn("隔离只读上下文", policy)
        self.assertIn("独立评审待验", policy)
        for tool_specific in ("codex", "xhigh", "ultra", "fork_turns", "reasoning.py"):
            self.assertNotIn(tool_specific, policy.lower())

    def test_codex_adapter_documents_effort_and_isolation_mapping(self):
        doc = (ROOT / "adapters/codex/README.md").read_text(encoding="utf-8")
        self.assertIn("xhigh", doc)
        self.assertIn('fork_turns="none"', doc)
        self.assertIn("config.toml.example", doc)


if __name__ == "__main__":
    unittest.main()
