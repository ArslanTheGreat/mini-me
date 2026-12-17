"""Pass 9 round 20: TalkBox closes when the GearGui panel opens."""

from __future__ import annotations

import pathlib
import subprocess
import tempfile
import unittest

from scripts.test import test_map_pass4_round5 as base

ROOT = pathlib.Path(__file__).resolve().parents[2]
TALK = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "TalkBox.luau"

SPEC_GEAR = r"""
local gear = Instance.new("ScreenGui", "GearGui")
gear.Enabled = true
gear.Parent = playerGui
local panel = Instance.new("GuiObject", "GearPanel")
panel.Visible = true
panel.AbsoluteSize = Vector2.new(296, 456)
panel.Parent = gear
talkRemote.OnClientEvent:Fire("Person Shopkeeper", { "Good ore buys good gear." })
want(box.Visible == true, "talk box opens")
want(hum.WalkSpeed == 0, "talking stops the walk")
heartbeat:Fire()
want(box.Visible == false, "GearGui panel closes the talk box")
want(box:GetAttribute("TalkOpen") == false, "the talk prompt is cleared")
want(box:GetAttribute("TalkText") == "", "TalkText is cleared")
want(hum.WalkSpeed == 18, "the walk speed is given back")
panel.Visible = false
talkRemote.OnClientEvent:Fire("Person Shopkeeper", { "Good ore buys good gear." })
want(box.Visible == true, "talk box opens again")
heartbeat:Fire()
want(box.Visible == true, "a closed GearGui panel leaves the talk box open")
print("PASS9 R20 GEAR OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass9Round20(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = TALK.read_text(encoding="utf-8")

    def test_gear_gui_is_in_the_panel_list(self) -> None:
        self.assertIn('local panels = { "HG_Bag", "HG_Gems", "HG_Shop", "GearGui" }', self.raw)
        panels = self.raw[self.raw.index("local panels = "):self.raw.index("local function panelOpen(): boolean")]
        self.assertIn('"GearGui"', panels)

    def test_panel_open_still_checks_every_panel_through_fieldbag_guards(self) -> None:
        block = self.raw[self.raw.index("local function panelOpen(): boolean"):self.raw.index("local function watch()")]
        self.assertIn("if fieldBagOpen() then", block)
        self.assertIn("for _, name in ipairs(panels) do", block)
        self.assertIn('if gui and gui:IsA("ScreenGui") and gui.Enabled == true then', block)
        self.assertIn("child.Visible and child.AbsoluteSize.Y > 200", block)
        self.assertLess(block.index("if fieldBagOpen() then"), block.index("for _, name in ipairs(panels) do"))

    def run_headless(self, spec: str, marker: str) -> None:
        binary = base.luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = self.raw
        if source.rstrip().endswith("return TalkBox"):
            source = source.rsplit("return TalkBox", 1)[0]
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "talk920.spec.luau"
            path.write_text(base.SHIM + "\n" + source + "\n" + spec, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_gear_panel_open_closes_the_talk_box(self) -> None:
        self.run_headless(SPEC_GEAR, "PASS9 R20 GEAR OK")


if __name__ == "__main__":
    unittest.main()
