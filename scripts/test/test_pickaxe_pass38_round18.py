"""Pass 38 round 18: MineLife.pickaxeInHand refuses a non-Instance character"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass38Round18Test(unittest.TestCase):
    def test_round_18(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MineLife.luau").read_text(encoding="utf-8"))
        fn = code[code.index('local function pickaxeInHand'):code.index('local function swingGap')]
        self.assertIn('if typeof(ch) ~= "Instance" then', fn)
        self.assertIn('return false', fn)
        self.assertNotEqual(-1, fn.find('if typeof(ch) ~= "Instance" then'), 'if typeof(ch) ~= "Instance" then')
        self.assertNotEqual(-1, fn.find('ch:GetChildren()'), 'ch:GetChildren()')
        self.assertLess(fn.find('if typeof(ch) ~= "Instance" then'), fn.find('ch:GetChildren()'), "guard must come before the read")


if __name__ == "__main__":
    unittest.main()
