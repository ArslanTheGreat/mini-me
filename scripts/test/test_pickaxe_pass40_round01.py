"""Pass 40 round 1: PhysicalMining.strike refuses a non-number raw Pick requirement"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass40Round01Test(unittest.TestCase):
    def test_round_01(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        fn = code[code.index('function PhysicalMining.strike'):code.index('function PhysicalMining.start')]
        self.assertIn('if type(rawNeed) ~= "number" and type(rawNeed) ~= "string" then', fn)
        self.assertIn('rawNeed = nil', fn)
        self.assertNotEqual(-1, fn.find('if type(rawNeed) ~= "number" and type(rawNeed) ~= "string" then'), 'if type(rawNeed) ~= "number" and type(rawNeed) ~= "string" then')
        self.assertNotEqual(-1, fn.find('tonumber(rawNeed)'), 'tonumber(rawNeed)')
        self.assertLess(fn.find('if type(rawNeed) ~= "number" and type(rawNeed) ~= "string" then'), fn.find('tonumber(rawNeed)'), "guard must come before the read")


if __name__ == "__main__":
    unittest.main()
