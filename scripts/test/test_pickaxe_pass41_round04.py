"""Pass 41 round 4: MineLife.resetVitals non-Instance player returns"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass41Round04Test(unittest.TestCase):
    def test_round_04(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MineLife.luau").read_text(encoding="utf-8"))
        fn = code[code.index('local function resetVitals(player: Player)'):code.index('local function startHealthLoop()')]
        for s in ['if typeof(player) ~= "Instance" then', 'return', 'player:SetAttribute("Mine_Health", MAX_HEALTH)']:
            self.assertIn(s, fn)
        self.assertLess(fn.index('if typeof(player) ~= "Instance" then'), fn.index('player:SetAttribute("Mine_Health", MAX_HEALTH)'), "guard must come before the read")
        self.assertLess(fn.index('return'), fn.index('player:SetAttribute("Mine_Health", MAX_HEALTH)'))

if __name__ == "__main__":
    unittest.main()
