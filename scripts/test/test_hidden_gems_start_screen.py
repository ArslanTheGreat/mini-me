"""v59.1 start-screen contract: wiring, one action, reduced motion and research limits."""

from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PROJECT = ROOT / "projects" / "hidden-gems"
CLIENT = PROJECT / "src" / "client"
SHARED = PROJECT / "src" / "shared"
TESTS = PROJECT / "tests"
SPEC = PROJECT / "assets" / "specs" / "start-screen.md"
RESEARCH = ROOT / "docs" / "start-screen-research.md"


class StartScreenTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.screen = (CLIENT / "StartScreen.luau").read_text(encoding="utf-8")
        cls.main = (CLIENT / "Main.client.luau").read_text(encoding="utf-8")
        cls.data = (SHARED / "StartScreenData.luau").read_text(encoding="utf-8")
        cls.spec = SPEC.read_text(encoding="utf-8")
        cls.research = RESEARCH.read_text(encoding="utf-8")

    def test_the_start_screen_is_wired_before_the_hud_is_shown(self) -> None:
        self.assertTrue((CLIENT / "StartScreen.luau").is_file())
        self.assertTrue((SHARED / "StartScreenData.luau").is_file())
        self.assertTrue((TESTS / "StartScreen.spec.luau").is_file())
        self.assertIn('WaitForChild("StartScreen")', self.main)
        self.assertIn("gui.Enabled = false", self.main)
        self.assertLess(self.main.index("gui.Enabled = false"), self.main.index("StartScreen.create"))
        self.assertIn("gui.Enabled = true", self.main)
        self.assertIn("if not start_ok then", self.main)
        self.assertIn("HUD shown directly", self.main)
        self.assertIn('Name = "HiddenGemsStart"', self.screen)
        self.assertIn("DisplayOrder = 50", self.screen)
        self.assertIn("ResetOnSpawn = false", self.screen)
        self.assertIn("IgnoreGuiInset = false", self.screen)

    def test_play_is_the_only_action_and_has_feedback(self) -> None:
        self.assertIn("TextButton", self.screen)
        self.assertIn('Name = "Play"', self.screen)
        self.assertIn("Text = Data.play", self.screen)
        self.assertIn("Activated", self.screen)
        self.assertIn("MouseEnter", self.screen)
        self.assertIn("MouseButton1Down", self.screen)
        self.assertIn("MouseButton1Up", self.screen)
        self.assertIn("KeyCode.Return", self.screen)
        self.assertIn("KeyCode.Space", self.screen)
        self.assertIn("if activated or not running then", self.screen)
        self.assertIn("onPlay", self.screen)
        self.assertIn("StartScreenLayout.compute", self.screen)
        self.assertNotIn("UISizeConstraint", self.screen)
        self.assertTrue((SHARED / "StartScreenLayout.luau").is_file())
        self.assertTrue((TESTS / "StartScreenLayout.spec.luau").is_file())
        # One visible CTA and one unlabeled click shield; no settings/credits/shop path.
        self.assertEqual(self.screen.count('Name = "Play"'), 1)
        self.assertEqual(self.screen.count('Name = "ClickShield"'), 1)
        for forbidden in ("Credits", "Settings", "Shop", "Continue"):
            self.assertNotIn(f'Name = "{forbidden}"', self.screen)

    def test_reduced_motion_and_safe_layout_are_first_class(self) -> None:
        self.assertIn("GuiService.ReducedMotionEnabled", self.screen)
        self.assertIn("apply_motion_preference", self.screen)
        self.assertIn("allTweens", self.screen)
        self.assertIn("motion_time", self.screen)
        self.assertIn("StartScreenLayout.compute", self.screen)
        self.assertIn("plan.button_h", self.screen)
        self.assertIn("background.BackgroundTransparency = 0", self.screen)
        self.assertIn("IgnoreGuiInset = false", self.screen)
        layout = (SHARED / "StartScreenLayout.luau").read_text(encoding="utf-8")
        self.assertIn("compact", layout)
        self.assertIn("844", (TESTS / "StartScreenLayout.spec.luau").read_text(encoding="utf-8"))
        self.assertNotIn(".Enabled = true", self.screen)

    def test_the_client_has_no_gameplay_authority(self) -> None:
        for forbidden in (
            "SetAttribute",
            "FireServer",
            "InvokeServer",
            "RemoteEvent",
            "Humanoid",
            "WalkSpeed",
            "JumpPower",
            ":SetPrimaryPartCFrame",
        ):
            self.assertNotIn(forbidden, self.screen, forbidden)
        self.assertIn('GetAttribute("CodexFound")', self.screen)
        self.assertIn('GetAttribute("CodexAll")', self.screen)
        self.assertIn("FIELD NOTES", self.screen)

    def test_research_is_part_of_the_visible_loop(self) -> None:
        self.assertIn("Discoveries.count()", self.data)
        self.assertIn("AssetForge.coverage().gems", self.data)
        self.assertIn("#Abyss.zones()", self.data)
        self.assertIn("CORE LOOP", self.data)
        self.assertIn("string.format", self.data)
        self.assertIn("fieldNotes", self.data)
        self.assertIn("marineBands", self.data)
        self.assertIn("Mythical sightings are server-tracked", self.data)
        self.assertGreaterEqual(self.data.count("RESEARCH PROMPT"), 4)
        self.assertIn("research card", self.spec.lower())
        self.assertIn("research as a core loop", self.research.lower())

    def test_spec_and_research_keep_the_process_contract(self) -> None:
        for heading in ("## Hero view", "## Turnaround view", "## Exploded structural view", "## Seven-point numerical contract"):
            self.assertIn(heading, self.spec)
        for point in ("Overview", "Proportions", "Parts", "Palette", "Glow", "Articulation", "Conflict"):
            self.assertIn(point, self.spec)
        self.assertIn("Hero view is absolute ground truth", self.spec)
        urls = re.findall(r"https://[^\s)]+", self.research)
        self.assertGreaterEqual(len(urls), 8, urls)
        self.assertIn("create.roblox.com/docs/production/game-design/onboarding", self.research)
        self.assertIn("create.roblox.com/docs/production/publishing/accessibility", self.research)
        self.assertIn("ReducedMotionEnabled", self.research)
        self.assertIn("not a playtest", self.research.lower())
        self.assertIn("has **not** been seen", self.spec)

    def test_spec_index_links_the_start_screen(self) -> None:
        readme = (PROJECT / "assets" / "specs" / "README.md").read_text(encoding="utf-8")
        self.assertIn("start-screen.md", readme)


if __name__ == "__main__":
    unittest.main()
