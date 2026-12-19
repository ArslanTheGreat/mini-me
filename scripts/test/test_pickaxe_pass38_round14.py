"""Pass 38 round 14: ToolOwn.equip refuses a non-Instance player"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass38Round14Test(unittest.TestCase):
    def test_round_14(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/ToolOwn.luau").read_text(encoding="utf-8"))
        fn = code[code.index('function ToolOwn.equip'):code.index('function ToolOwn.start')]
        self.assertIn('if typeof(player) ~= "Instance" then', fn)
        self.assertIn('return "no player"', fn)
        self.assertNotEqual(-1, fn.find('if typeof(player) ~= "Instance" then'), 'if typeof(player) ~= "Instance" then')
        self.assertNotEqual(-1, fn.find('local char = player.Character'), 'local char = player.Character')
        self.assertLess(fn.find('if typeof(player) ~= "Instance" then'), fn.find('local char = player.Character'), "guard must come before the read")


if __name__ == "__main__":
    unittest.main()
