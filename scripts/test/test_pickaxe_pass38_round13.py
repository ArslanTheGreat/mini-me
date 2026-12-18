"""Pass 38 round 13: OreNodes.letter refuses a non-number or non-finite index"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass38Round13Test(unittest.TestCase):
    def test_round_13(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/OreNodes.luau").read_text(encoding="utf-8"))
        fn = code[code.index('function OreNodes.letter'):code.index('function OreNodes.folders')]
        self.assertIn('if type(index) ~= "number" or index ~= index or math.abs(index) == math.huge then', fn)
        self.assertIn('index = 1', fn)
        self.assertNotEqual(-1, fn.find('if type(index) ~= "number" or index ~= index or math.abs(index) == math.huge then'), 'if type(index) ~= "number" or index ~= index or math.abs(index) == math.huge then')
        self.assertNotEqual(-1, fn.find('math.max(1, index)'), 'math.max(1, index)')
        self.assertLess(fn.find('if type(index) ~= "number" or index ~= index or math.abs(index) == math.huge then'), fn.find('math.max(1, index)'), "guard must come before the read")


if __name__ == "__main__":
    unittest.main()
