"""Pass 9 round 6: RushHud hides the carry line while the field guide panel is open."""

from __future__ import annotations

import pathlib
import subprocess
import tempfile
import unittest

from scripts.test import test_map_pass4_round19 as base

ROOT = pathlib.Path(__file__).resolve().parents[2]
RUSH = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "RushHud.luau"

SPEC_GUIDE = r"""
local guideGui = playerGui:FindFirstChild("GuideHud")
want(guideGui ~= nil, "GuideHud exists")
guideGui:SetAttribute("FieldGuide", true)
guideGui:FindFirstChild("FieldGuide").Visible = true
player:SetAttribute("Rush_Carry", true)
player:SetAttribute("Rush_CarryText", "HEAVY CORE")
player:GetAttributeChangedSignal("Rush_Carry"):Fire()
want(carry.Visible == false, "carry line is hidden while the field guide is open")
guideGui:FindFirstChild("FieldGuide").Visible = false
guideGui:SetAttribute("FieldGuide", false)
guideGui:GetAttributeChangedSignal("FieldGuide"):Fire()
want(carry.Visible == true, "carry line returns when the field guide closes")
print("PASS9 R6 GUIDE OK")
"""


class MapPass9Round6(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = RUSH.read_text(encoding="utf-8")

    def test_rush_hud_reads_the_field_guide_state(self) -> None:
        self.assertIn("local function guideOpen(): boolean", self.raw)
        guide = self.raw[self.raw.index("local function guideOpen(): boolean"):self.raw.index("local function drawLine()")]
        self.assertIn('playerGui:FindFirstChild("GuideHud")', guide)
        self.assertIn('guide:GetAttribute("FieldGuide") == true', guide)
        self.assertIn('guide:FindFirstChild("FieldGuide")', guide)
        self.assertIn("field.Visible == true", guide)
        self.assertIn("local blocked = guideOpen()", self.raw)
        self.assertIn("local showCarry = hasCore and not blocked", self.raw)
        self.assertIn("if hasCore and not blocked then", self.raw)

    def test_guide_attribute_change_refreshes_and_loop_catches_late_guides(self) -> None:
        tail = self.raw[self.raw.index("local function watchGuide()"):]
        self.assertIn('guide:GetAttributeChangedSignal("FieldGuide"):Connect(refresh)', tail)
        self.assertIn("watchGuide()", tail)
        loop = tail[tail.index("task.spawn(function()"):]
        self.assertIn("watchGuide()", loop)
        self.assertIn("if guideOpen() ~= lastGuideOpen then", loop)
        self.assertIn("refresh()", loop)

    def run_spec(self, spec: str, marker: str) -> None:
        binary = base.luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        rush = self.raw.rstrip().removesuffix('print("[Rush] rush hud up")')
        first, rest = rush.split("\n", 1)
        prelude = (
            'local guideGui = newInstance("ScreenGui", "GuideHud")\n'
            '-- Pass 10 round 18 (7beb725a): a live ScreenGui starts Enabled, so guideOpen reads it.\n'
            "guideGui.Enabled = true\n"
            'guideGui:SetAttribute("FieldGuide", false)\n'
            "guideGui.Parent = playerGui\n"
            'local fieldGuide = newInstance("Frame", "FieldGuide")\n'
            "fieldGuide.Visible = false\n"
            "fieldGuide.Parent = guideGui\n"
        )
        source = base.SETUP.replace("__RUSH_SOURCE__", first + "\n" + prelude + rest) + "\n" + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "rush96.spec.luau"
            path.write_text(base.SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_open_field_guide_hides_and_close_restores_the_carry_line(self) -> None:
        self.run_spec(SPEC_GUIDE, "PASS9 R6 GUIDE OK")


if __name__ == "__main__":
    unittest.main()
