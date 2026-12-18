"""Pass 41 round 1: ToolOwn.toolName non-Instance player is cleared"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass41Round01Test(unittest.TestCase):
    def test_round_01(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/ToolOwn.luau").read_text(encoding="utf-8"))
        fn = code[code.index('local function toolName(id, player)'):code.index('local function pickaxeRecord(tier)')]
        for s in ['if typeof(player) ~= "Instance" then', 'player = nil', 'player and player:GetAttribute("BETA_Pick")']:
            self.assertIn(s, fn)
        self.assertLess(fn.index('if typeof(player) ~= "Instance" then'), fn.index('player and player:GetAttribute("BETA_Pick")'), "guard must come before the read")
        self.assertLess(fn.index('player = nil'), fn.index('player and player:GetAttribute("BETA_Pick")'))

if __name__ == "__main__":
    unittest.main()
