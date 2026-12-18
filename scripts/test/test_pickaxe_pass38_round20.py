"""Pass 38 round 20: ToolOwn.sanitize clears a non-Instance character"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass38Round20Test(unittest.TestCase):
    def test_round_20(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/ToolOwn.luau").read_text(encoding="utf-8"))
        fn = code[code.index('function ToolOwn.sanitize'):code.index('local function findOne')]
        self.assertIn('if char and typeof(char) ~= "Instance" then', fn)
        self.assertIn('char = nil', fn)
        self.assertNotEqual(-1, fn.find('if char and typeof(char) ~= "Instance" then'), 'if char and typeof(char) ~= "Instance" then')
        self.assertNotEqual(-1, fn.find('char and char:GetChildren()'), 'char and char:GetChildren()')
        self.assertLess(fn.find('if char and typeof(char) ~= "Instance" then'), fn.find('char and char:GetChildren()'), "guard must come before the read")


if __name__ == "__main__":
    unittest.main()
