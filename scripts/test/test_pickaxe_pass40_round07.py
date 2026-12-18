"""Pass 40 round 7: OreNodes.letter refuses an empty LETTERS table"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass40Round07Test(unittest.TestCase):
    def test_round_07(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/OreNodes.luau").read_text(encoding="utf-8"))
        fn = code[code.index('function OreNodes.letter'):code.index('function OreNodes.folders')]
        self.assertIn('if #letters == 0 then', fn)
        self.assertIn('return "I"', fn)
        self.assertNotEqual(-1, fn.find('if #letters == 0 then'), 'if #letters == 0 then')
        self.assertNotEqual(-1, fn.find('math.max(1, n)'), 'math.max(1, n)')
        self.assertLess(fn.find('if #letters == 0 then'), fn.find('math.max(1, n)'), "guard must come before the read")


if __name__ == "__main__":
    unittest.main()
