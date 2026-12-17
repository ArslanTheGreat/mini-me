"""Pass 22 round 18: PickaxeCarry.attach requires HGGrip Part0 to be Right Arm."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass22Round18Test(unittest.TestCase):
    def test_round_18(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        sl = code[code.index('function PickaxeCarry.attach(tool, character)'):code.index('local st = {')]
        pos = 0
        at = sl.find('if not arm or not arm:IsA("BasePart") then', pos)
        self.assertNotEqual(-1, at, 'if not arm or not arm:IsA("BasePart") then')
        pos = at + 1
        at = sl.find('if joint.Part0 ~= arm then', pos)
        self.assertNotEqual(-1, at, 'if joint.Part0 ~= arm then')
        pos = at + 1
        at = sl.find('return nil', pos)
        self.assertNotEqual(-1, at, 'return nil')
        pos = at + 1

if __name__ == "__main__":
    unittest.main()
