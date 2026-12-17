"""Pass 7 round 5: ToolInput restores a shield handle when Blocking ends or the shield leaves the hand."""

from __future__ import annotations

import pathlib
import subprocess
import tempfile
import unittest

from scripts.test import test_map_pass7_round4 as base

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "ToolInput.luau"

SPEC_BLOCK_OFF = r"""
local base = Color3.fromRGB(100, 120, 140)
local tool, handle = newTool("shield", base)
addChild(char, tool)
player:SetAttribute("Blocking", true)
player:GetAttributeChangedSignal("Blocking"):Fire()
want(sameColor(handle.Color, Color3.fromRGB(206, 214, 226)), "blocking shield turns pale")
player:SetAttribute("Blocking", false)
player:GetAttributeChangedSignal("Blocking"):Fire()
want(sameColor(handle.Color, base), "base colour returns when blocking ends")
print("PASS7 R5 BLOCK OFF OK")
"""

SPEC_UNEQUIP = r"""
local base = Color3.fromRGB(120, 90, 60)
local tool, handle = newTool("shield", base)
addChild(char, tool)
player:SetAttribute("Blocking", true)
player:GetAttributeChangedSignal("Blocking"):Fire()
want(sameColor(handle.Color, Color3.fromRGB(206, 214, 226)), "blocking shield turns pale")
removeChild(char, tool)
want(sameColor(handle.Color, base), "old handle restores its base colour on unequip, got " .. tostring(handle.Color and handle.Color.R))
local secondBase = Color3.fromRGB(70, 90, 120)
local shield2, handle2 = newTool("shield", secondBase)
addChild(char, shield2)
player:SetAttribute("Blocking", true)
player:GetAttributeChangedSignal("Blocking"):Fire()
want(sameColor(handle2.Color, Color3.fromRGB(206, 214, 226)), "second shield turns pale while blocking")
local sack, sackHandle = newTool("sack", Color3.fromRGB(10, 20, 30))
addChild(char, sack)
removeChild(char, shield2)
want(sameColor(handle2.Color, secondBase), "swapped-out shield restores its own base colour")
print("PASS7 R5 UNEQUIP OK")
"""


class MapPass7Round5(unittest.TestCase):
    def setUp(self) -> None:
        self.src = SRC.read_text(encoding="utf-8")

    def test_shield_view_tracks_hand_and_restores_old_handle(self) -> None:
        self.assertIn("local shieldHandle: BasePart? = nil", self.src)
        self.assertIn("local shieldTool: Tool? = nil", self.src)
        self.assertIn("local function restoreShield()", self.src)
        self.assertIn("if not handle or not tool or typeof(base) ~= \"Color3\" then", self.src)
        self.assertIn("restoreShield()", self.src)
        self.assertIn('showShield(id == "shield" and player:GetAttribute("Blocking") == true)', self.src)
        self.assertIn("showShield(false)", self.src[self.src.index("player.CharacterRemoving:Connect"):])

    def run_headless(self, spec: str, marker: str) -> None:
        binary = base.luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = base.SETUP.replace("__SOURCE__", self.src.rstrip().removesuffix('return "ToolInput ready"')) + "\n" + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "toolinput75.spec.luau"
            path.write_text(base.SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_blocking_off_restores_the_shield_base_colour(self) -> None:
        self.run_headless(SPEC_BLOCK_OFF, "PASS7 R5 BLOCK OFF OK")

    def test_unequip_or_swap_while_blocking_restores_the_old_handle(self) -> None:
        self.run_headless(SPEC_UNEQUIP, "PASS7 R5 UNEQUIP OK")


if __name__ == "__main__":
    unittest.main()
