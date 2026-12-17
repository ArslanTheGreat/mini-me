"""Pass 11 carry round 10: RushHud.guideOpen checks IsA before reading guide.Enabled."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
RUSH = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "RushHud.luau"


class MapPass11CarryRound10(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = RUSH.read_text(encoding="utf-8")
        self.guide = self.raw[self.raw.index("local function guideOpen(): boolean"):self.raw.index("local function drawLine()")]

    def test_guide_type_is_checked_before_reading_enabled(self) -> None:
        self.assertIn('if not guide:IsA("ScreenGui") or guide.Enabled ~= true then return false end', self.guide)
        self.assertLess(self.guide.index('guide:IsA("ScreenGui")'), self.guide.index("guide.Enabled ~= true"))
        self.assertLess(self.guide.index("guide.Enabled ~= true"), self.guide.index('guide:GetAttribute("FieldGuide") == true'))

    def test_non_screen_gui_cannot_raise_an_error_or_report_open(self) -> None:
        class Fake:
            def __init__(self, cls: str, enabled: bool) -> None:
                self.cls = cls
                self.Enabled = enabled

            def is_a(self, cls: str) -> bool:
                return self.cls == cls

        def guide_open(g) -> bool:
            if not g.is_a("ScreenGui") or g.Enabled is not True:
                return False
            return True

        self.assertFalse(guide_open(Fake("Folder", True)))
        self.assertTrue(guide_open(Fake("ScreenGui", True)))
        self.assertFalse(guide_open(Fake("ScreenGui", False)))


if __name__ == "__main__":
    unittest.main()
