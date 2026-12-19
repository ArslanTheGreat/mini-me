"""Pass 41 round 16: ToolOwn.ours refuses a non-Instance tool"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass41Round16Test(unittest.TestCase):
    def test_round_16(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/ToolOwn.luau").read_text(encoding="utf-8"))
        fn = code[code.index('local function ours'):code.index('function ToolOwn.sanitizeStarterPack')]
        self.assertIn('if typeof(tool) ~= "Instance" then', fn)
        self.assertIn('return false', fn)
        self.assertNotEqual(-1, fn.find('if typeof(tool) ~= "Instance" then'), 'if typeof(tool) ~= "Instance" then')
        self.assertNotEqual(-1, fn.find('tool:GetAttribute("ToolId")'), 'tool:GetAttribute("ToolId")')
        self.assertLess(fn.find('if typeof(tool) ~= "Instance" then'), fn.find('tool:GetAttribute("ToolId")'), "guard must come before the read")


if __name__ == "__main__":
    unittest.main()
