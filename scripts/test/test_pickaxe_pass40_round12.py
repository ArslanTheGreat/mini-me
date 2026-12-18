"""Pass 40 round 12: PhysicalMining.report clears a non-Instance seam"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass40Round12Test(unittest.TestCase):
    def test_round_12(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        fn = code[code.index('function PhysicalMining.report'):code.index('return PhysicalMining')]
        self.assertIn('if typeof(seam) ~= "Instance" then', fn)
        self.assertIn('seam = nil', fn)
        self.assertNotEqual(-1, fn.find('if typeof(seam) ~= "Instance" then'), 'if typeof(seam) ~= "Instance" then')
        self.assertNotEqual(-1, fn.find('seam:GetAttribute("MineStr")'), 'seam:GetAttribute("MineStr")')
        self.assertLess(fn.find('if typeof(seam) ~= "Instance" then'), fn.find('seam:GetAttribute("MineStr")'), "guard must come before the read")


if __name__ == "__main__":
    unittest.main()
