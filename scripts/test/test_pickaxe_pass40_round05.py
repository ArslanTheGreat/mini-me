"""Pass 40 round 5: MineLife.swingGap refuses a non-number ladder gap entry"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass40Round05Test(unittest.TestCase):
    def test_round_05(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MineLife.luau").read_text(encoding="utf-8"))
        fn = code[code.index('local function swingGap'):code.index('local function startRemotes')]
        self.assertIn('if type(rawGap) ~= "number" and type(rawGap) ~= "string" then', fn)
        self.assertIn('rawGap = nil', fn)
        self.assertNotEqual(-1, fn.find('if type(rawGap) ~= "number" and type(rawGap) ~= "string" then'), 'if type(rawGap) ~= "number" and type(rawGap) ~= "string" then')
        self.assertNotEqual(-1, fn.find('tonumber(rawGap)'), 'tonumber(rawGap)')
        self.assertLess(fn.find('if type(rawGap) ~= "number" and type(rawGap) ~= "string" then'), fn.find('tonumber(rawGap)'), "guard must come before the read")


if __name__ == "__main__":
    unittest.main()
