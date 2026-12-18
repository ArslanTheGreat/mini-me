"""Pass 41 round 18: ToolOwn.findOne refuses a non-string tool id"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass41Round18Test(unittest.TestCase):
    def test_round_18(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/ToolOwn.luau").read_text(encoding="utf-8"))
        fn = code[code.index('local function findOne'):code.index('function ToolOwn.sync')]
        self.assertIn('if type(id) ~= "string" then', fn)
        self.assertIn('return nil', fn)
        self.assertNotEqual(-1, fn.find('if type(id) ~= "string" then'), 'if type(id) ~= "string" then')
        self.assertNotEqual(-1, fn.find('toolName(id, player)'), 'toolName(id, player)')
        self.assertLess(fn.find('if type(id) ~= "string" then'), fn.find('toolName(id, player)'), "guard must come before the read")


if __name__ == "__main__":
    unittest.main()
