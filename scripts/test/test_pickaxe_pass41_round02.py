"""Pass 41 round 2: ToolOwn.toolName non-string id returns a safe prefix"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass41Round02Test(unittest.TestCase):
    def test_round_02(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/ToolOwn.luau").read_text(encoding="utf-8"))
        fn = code[code.index('local function toolName(id, player)'):code.index('local function pickaxeRecord(tier)')]
        for s in ['if type(id) ~= "string" then', 'return "HG_Tool_"', 'if id == "pickaxe" then']:
            self.assertIn(s, fn)
        self.assertLess(fn.index('if type(id) ~= "string" then'), fn.index('if id == "pickaxe" then'), "guard must come before the read")
        self.assertLess(fn.index('return "HG_Tool_"'), fn.index('if id == "pickaxe" then'))

if __name__ == "__main__":
    unittest.main()
