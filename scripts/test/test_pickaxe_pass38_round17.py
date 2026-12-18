"""Pass 38 round 17: MineLife.startBatBites refuses a non-number raw root timer"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass38Round17Test(unittest.TestCase):
    def test_round_17(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MineLife.luau").read_text(encoding="utf-8"))
        fn = code[code.index('local function startBatBites'):code.index('local started = false')]
        self.assertIn('if type(rawRootUntil) ~= "number" and type(rawRootUntil) ~= "string" then', fn)
        self.assertIn('rawRootUntil = nil', fn)
        self.assertNotEqual(-1, fn.find('if type(rawRootUntil) ~= "number" and type(rawRootUntil) ~= "string" then'), 'if type(rawRootUntil) ~= "number" and type(rawRootUntil) ~= "string" then')
        self.assertNotEqual(-1, fn.find('tonumber(rawRootUntil)'), 'tonumber(rawRootUntil)')
        self.assertLess(fn.find('if type(rawRootUntil) ~= "number" and type(rawRootUntil) ~= "string" then'), fn.find('tonumber(rawRootUntil)'), "guard must come before the read")


if __name__ == "__main__":
    unittest.main()
