"""Pass 39 round 10: PhysicalMining.pickaxeInHand refuses a non-Instance character"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass39Round10Test(unittest.TestCase):
    def test_round_10(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        fn = code[code.index('local function pickaxeInHand'):code.index('local function ladderModule')]
        self.assertIn('if typeof(char) ~= "Instance" then', fn)
        self.assertIn('return nil', fn)
        self.assertNotEqual(-1, fn.find('if typeof(char) ~= "Instance" then'), 'if typeof(char) ~= "Instance" then')
        self.assertNotEqual(-1, fn.find('char:GetChildren()'), 'char:GetChildren()')
        self.assertLess(fn.find('if typeof(char) ~= "Instance" then'), fn.find('char:GetChildren()'), "guard must come before the read")


if __name__ == "__main__":
    unittest.main()
