"""Structure checks: playbooks have the five mandatory sections, configs parse."""

from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

REQUIRED_SECTIONS = (
    "## Goal",
    "## Execution Steps",
    "## Hard Rules",
    "## Toolbox Links",
    "## Done Means",
)


class StructureTests(unittest.TestCase):
    def test_all_playbooks_have_five_sections(self) -> None:
        playbooks = sorted((ROOT / "playbooks").glob("*.md"))
        self.assertEqual(
            [p.stem for p in playbooks],
            ["ai-videos", "clipping", "phase2-expansion", "roblox", "tiktok-shop"],
        )
        for path in playbooks:
            text = path.read_text(encoding="utf-8")
            for section in REQUIRED_SECTIONS:
                self.assertIn(section, text, f"{path.name} missing {section}")

    def test_configs_parse_and_match_playbooks(self) -> None:
        rules = json.loads((ROOT / "config" / "shield_rules.json").read_text(encoding="utf-8"))
        routing = json.loads((ROOT / "config" / "routing_config.json").read_text(encoding="utf-8"))
        self.assertEqual(sorted(rules["departments"]), ["ai-videos", "clipping", "roblox", "tiktok-shop", "trading"])
        self.assertIn(rules["mode"], ("autopilot", "strict"))
        self.assertIn("trading", rules["simulation_only_departments"])
        self.assertIn("ad_spend", rules["gated_actions"])
        for name, dept in rules["departments"].items():
            for cap in ("monthly_api_usd_cap", "monthly_ad_credit_cap", "daily_ad_credit_cap"):
                self.assertIsInstance(dept[cap], (int, float), f"{name} missing {cap}")
        self.assertTrue(routing["tiers"])
        self.assertEqual(routing["reviewer"]["rubric_source"], "playbooks/<dept>.md#done-means")

    def test_root_specs_exist(self) -> None:
        for name in ("CLAUDE.md", "AGENTS.md"):
            text = (ROOT / name).read_text(encoding="utf-8")
            self.assertGreater(len(text), 500, f"{name} looks empty")

    def test_agent_contracts_keep_default_to_done(self) -> None:
        for name in ("CLAUDE.md", "AGENTS.md", "README.md"):
            text = (ROOT / name).read_text(encoding="utf-8")
            self.assertIn("Default to done", text, f"{name} lost the autonomy contract")
            self.assertIn("maintain.py", text, f"{name} lost the upkeep gate")
        self.assertTrue((ROOT / "scripts" / "maintain.py").is_file())
        self.assertTrue((ROOT / "docs" / "tooling.md").is_file())


if __name__ == "__main__":
    unittest.main()
