"""Pass 38 round 16: MineLife.healthOf refuses a non-Instance player"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass38Round16Test(unittest.TestCase):
    def test_round_16(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MineLife.luau").read_text(encoding="utf-8"))
        fn = code[code.index('local function healthOf'):code.index('local function hurt')]
        self.assertIn('if typeof(player) ~= "Instance" then', fn)
        self.assertIn('return MAX_HEALTH', fn)
        self.assertNotEqual(-1, fn.find('if typeof(player) ~= "Instance" then'), 'if typeof(player) ~= "Instance" then')
        self.assertNotEqual(-1, fn.find('player:GetAttribute("Mine_Health")'), 'player:GetAttribute("Mine_Health")')
        self.assertLess(fn.find('if typeof(player) ~= "Instance" then'), fn.find('player:GetAttribute("Mine_Health")'), "guard must come before the read")


if __name__ == "__main__":
    unittest.main()
