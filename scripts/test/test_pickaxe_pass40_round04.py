"""Pass 40 round 4: MineLife.swingGap refuses a non-number raw BETA_Pick attribute"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass40Round04Test(unittest.TestCase):
    def test_round_04(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MineLife.luau").read_text(encoding="utf-8"))
        fn = code[code.index('local function swingGap'):code.index('local function startRemotes')]
        self.assertIn('if type(rawPick) ~= "number" and type(rawPick) ~= "string" then', fn)
        self.assertIn('rawPick = nil', fn)
        self.assertNotEqual(-1, fn.find('if type(rawPick) ~= "number" and type(rawPick) ~= "string" then'), 'if type(rawPick) ~= "number" and type(rawPick) ~= "string" then')
        self.assertNotEqual(-1, fn.find('tonumber(rawPick)'), 'tonumber(rawPick)')
        self.assertLess(fn.find('if type(rawPick) ~= "number" and type(rawPick) ~= "string" then'), fn.find('tonumber(rawPick)'), "guard must come before the read")


if __name__ == "__main__":
    unittest.main()
