"""Pass 41 round 19: PickaxeJuiceClient.pickNow refuses a non-number BETA_Pick attribute"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass41Round19Test(unittest.TestCase):
    def test_round_19(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index('local function pickNow'):code.index('local function profileNow')]
        self.assertIn('if type(rawPick) ~= "number" then', fn)
        self.assertIn('rawPick = 1', fn)
        self.assertNotEqual(-1, fn.find('if type(rawPick) ~= "number" then'), 'if type(rawPick) ~= "number" then')
        self.assertNotEqual(-1, fn.find('return rawPick'), 'return rawPick')
        self.assertLess(fn.find('if type(rawPick) ~= "number" then'), fn.find('return rawPick'), "guard must come before the read")


if __name__ == "__main__":
    unittest.main()
