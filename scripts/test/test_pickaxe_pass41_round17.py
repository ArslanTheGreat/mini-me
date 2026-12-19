"""Pass 41 round 17: ToolOwn.pickaxeCurrent refuses a non-Instance tool"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass41Round17Test(unittest.TestCase):
    def test_round_17(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/ToolOwn.luau").read_text(encoding="utf-8"))
        fn = code[code.index('local function pickaxeCurrent'):code.index('local function wantedIds')]
        self.assertIn('if typeof(tool) ~= "Instance" then', fn)
        self.assertIn('return false', fn)
        self.assertNotEqual(-1, fn.find('if typeof(tool) ~= "Instance" then'), 'if typeof(tool) ~= "Instance" then')
        self.assertNotEqual(-1, fn.find('tool.Name:find("_retired_")'), 'tool.Name:find("_retired_")')
        self.assertLess(fn.find('if typeof(tool) ~= "Instance" then'), fn.find('tool.Name:find("_retired_")'), "guard must come before the read")


if __name__ == "__main__":
    unittest.main()
