"""Pass 10 round 18: RushHud.guideOpen ignores a disabled GuideHud ScreenGui."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
RUSH = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "RushHud.luau"


class MapPass10Round18(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = RUSH.read_text(encoding="utf-8")
        self.guide = self.raw[self.raw.index("local function guideOpen(): boolean"):self.raw.index("local function drawLine()")]

    def test_disabled_guide_screen_gui_is_not_open(self) -> None:
        self.assertIn('if not guide:IsA("ScreenGui") or guide.Enabled ~= true then return false end', self.guide)
        self.assertLess(self.guide.index("guide.Enabled ~= true"), self.guide.index('guide:GetAttribute("FieldGuide") == true'))
        self.assertIn('playerGui:FindFirstChild("GuideHud")', self.guide)
        self.assertIn('guide:FindFirstChild("FieldGuide")', self.guide)

    def test_disabled_guide_simulation(self) -> None:
        def guide_open(enabled: bool, attr: bool, field_visible: bool) -> bool:
            if not enabled:
                return False
            if attr:
                return True
            return field_visible

        self.assertFalse(guide_open(False, True, True))
        self.assertTrue(guide_open(True, True, True))
        self.assertTrue(guide_open(True, False, True))
        self.assertFalse(guide_open(True, False, False))


if __name__ == "__main__":
    unittest.main()
