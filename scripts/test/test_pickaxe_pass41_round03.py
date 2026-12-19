"""Pass 41 round 3: ToolOwn.pickaxeCurrent non-Instance player returns false"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass41Round03Test(unittest.TestCase):
    def test_round_03(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/ToolOwn.luau").read_text(encoding="utf-8"))
        fn = code[code.index('local function pickaxeCurrent(player, id, tool)'):code.index('local function wantedIds(player)')]
        for s in ['if typeof(player) ~= "Instance" then', 'return false', 'player:GetAttribute("BETA_Pick")']:
            self.assertIn(s, fn)
        self.assertLess(fn.index('if typeof(player) ~= "Instance" then'), fn.index('player:GetAttribute("BETA_Pick")'), "guard must come before the read")
        self.assertLess(fn.index('return false'), fn.index('player:GetAttribute("BETA_Pick")'))

if __name__ == "__main__":
    unittest.main()
