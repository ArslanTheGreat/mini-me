"""Pass 41 round 15: MineLife.swingGap clears non-Instance characters"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass41Round15Test(unittest.TestCase):
    def test_round_15(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MineLife.luau").read_text(encoding="utf-8"))
        fn = code[code.index('local function swingGap'):code.index('local function startRemotes')]
        self.assertIn('if ch and typeof(ch) ~= "Instance" then', fn)
        self.assertIn('ch = nil', fn)
        self.assertNotEqual(-1, fn.find('if ch and typeof(ch) ~= "Instance" then'), 'if ch and typeof(ch) ~= "Instance" then')
        self.assertNotEqual(-1, fn.find('ch:GetChildren()'), 'ch:GetChildren()')
        self.assertLess(fn.find('if ch and typeof(ch) ~= "Instance" then'), fn.find('ch:GetChildren()'), "guard must come before the read")
        self.assertIn('if ch2 and typeof(ch2) ~= "Instance" then', fn)
        self.assertNotEqual(-1, fn.find('if ch2 and typeof(ch2) ~= "Instance" then'), 'if ch2 and typeof(ch2) ~= "Instance" then')
        self.assertNotEqual(-1, fn.find('ch2:GetChildren()'), 'ch2:GetChildren()')
        self.assertLess(fn.find('if ch2 and typeof(ch2) ~= "Instance" then'), fn.find('ch2:GetChildren()'), "guard must come before the read")


if __name__ == "__main__":
    unittest.main()
