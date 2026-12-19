"""Pass 23 round 1: Pickaxe.grip refuses a non-BasePart Right Arm."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass23Round01Test(unittest.TestCase):
    def test_round_01(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/Pickaxe.luau").read_text(encoding="utf-8"))
        start = code.index('function Pickaxe.grip(tool, character)')
        sl = code[start:code.index('local size = handle.Size', start)]
        pos = 0
        at = sl.find('if not hand:IsA("BasePart") then', pos)
        self.assertNotEqual(-1, at, 'if not hand:IsA("BasePart") then')
        pos = at + 1
        at = sl.find('return nil', pos)
        self.assertNotEqual(-1, at, 'return nil')
        pos = at + 1

if __name__ == "__main__":
    unittest.main()
