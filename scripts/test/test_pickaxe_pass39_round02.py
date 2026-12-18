"""Pass 39 round 2: PhysicalMining.report refuses a non-number raw Stage attribute"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass39Round02Test(unittest.TestCase):
    def test_round_02(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        fn = code[code.index('function PhysicalMining.report'):code.index('return PhysicalMining')]
        self.assertIn('if type(rawStage) ~= "number" and type(rawStage) ~= "string" then', fn)
        self.assertIn('rawStage = nil', fn)
        self.assertNotEqual(-1, fn.find('if type(rawStage) ~= "number" and type(rawStage) ~= "string" then'), 'if type(rawStage) ~= "number" and type(rawStage) ~= "string" then')
        self.assertNotEqual(-1, fn.find('tonumber(rawStage)'), 'tonumber(rawStage)')
        self.assertLess(fn.find('if type(rawStage) ~= "number" and type(rawStage) ~= "string" then'), fn.find('tonumber(rawStage)'), "guard must come before the read")


if __name__ == "__main__":
    unittest.main()
