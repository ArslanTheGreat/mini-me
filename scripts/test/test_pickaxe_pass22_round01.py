"""Pass 22 round 1: Pickaxe.grip refuses a non-finite Handle Size."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass22Round01Test(unittest.TestCase):
    def test_round_01(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/Pickaxe.luau").read_text(encoding="utf-8"))
        sl = code[code.index('function Pickaxe.grip(tool, character)'):code.index('local existing = hand:FindFirstChild("HGGrip")')]
        pos = 0
        at = sl.find('local size = handle.Size', pos)
        self.assertNotEqual(-1, at, 'local size = handle.Size')
        pos = at + 1
        at = sl.find('local longest = math.max(size.X, size.Y, size.Z)', pos)
        self.assertNotEqual(-1, at, 'local longest = math.max(size.X, size.Y, size.Z)')
        pos = at + 1
        at = sl.find('if longest ~= longest or math.abs(longest) == math.huge or longest <= 0 then', pos)
        self.assertNotEqual(-1, at, 'if longest ~= longest or math.abs(longest) == math.huge or longest <= 0 then')
        pos = at + 1
        at = sl.find('return nil', pos)
        self.assertNotEqual(-1, at, 'return nil')
        pos = at + 1
        at = sl.find('local c0, c1 = Pickaxe.gripFrames(handle, hand)', pos)
        self.assertNotEqual(-1, at, 'local c0, c1 = Pickaxe.gripFrames(handle, hand)')
        pos = at + 1

if __name__ == "__main__":
    unittest.main()
