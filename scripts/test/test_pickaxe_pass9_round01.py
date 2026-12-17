"""Pass 9 round 1: an open HUD panel blocks swing input and pattern reset."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass9Round01Test(unittest.TestCase):
    def test_edge_menu_guard_on_swing(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/MineLifeClient.luau").read_text(encoding="utf-8"))
        helper = code[code.index("local function edgeMenuOpen(): boolean"):code.index("local function liveSwingRemote()")]
        swing = code[code.index("local function swing()"):code.index("local patternConn = nil")]
        self.assertIn('local mode = playerGui and playerGui:GetAttribute("EdgeMenu")', helper)
        self.assertIn('return mode ~= nil and mode ~= false and mode ~= ""', helper)
        self.assertIn("if edgeMenuOpen() then", swing)
        self.assertLess(swing.index("if edgeMenuOpen() then"), swing.index("local ch = player.Character"))
        self.assertLess(swing.index("if edgeMenuOpen() then"), swing.index("PickaxeClip.patternReset(pattern)"))


if __name__ == "__main__":
    unittest.main()
