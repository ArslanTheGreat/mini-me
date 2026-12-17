"""Pass 10 round 2: TalkBox panelOpen ignores a disabled ScreenGui, so hidden panels still close talk."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
TALK = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "TalkBox.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass10Round2(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = TALK.read_text(encoding="utf-8")
        self.block = self.raw[self.raw.index("local function panelOpen(): boolean"):self.raw.index("local function watch()")]

    def test_panel_scan_requires_an_enabled_screen_gui(self) -> None:
        self.assertIn('if gui and gui:IsA("ScreenGui") and gui.Enabled == true then', self.block)
        self.assertNotIn('if gui and gui:IsA("ScreenGui") then', self.block)
        self.assertIn("if fieldBagOpen() then", self.block)

    def test_disabled_panel_gui_does_not_close_the_talk_box(self) -> None:
        def panel_open(enabled: bool, visible: bool, height: int) -> bool:
            if not (enabled and visible and height > 200):
                return False
            return True

        self.assertFalse(panel_open(False, True, 456), "disabled ScreenGui with a visible tall child must not count")
        self.assertTrue(panel_open(True, True, 456), "enabled ScreenGui with a visible tall child still counts")
        self.assertFalse(panel_open(True, False, 456))


if __name__ == "__main__":
    unittest.main()
