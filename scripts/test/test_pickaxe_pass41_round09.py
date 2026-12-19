"""Pass 41 round 9: ToolInput.cooldownOf refuses a non-Instance tool"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass41Round09Test(unittest.TestCase):
    def test_round_09(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/ToolInput.luau").read_text(encoding="utf-8"))
        fn = code[code.index('local function cooldownOf'):code.index('local function ready')]
        self.assertIn('if typeof(tool) ~= "Instance" then', fn)
        self.assertIn('return 0.4', fn)
        self.assertNotEqual(-1, fn.find('if typeof(tool) ~= "Instance" then'), 'if typeof(tool) ~= "Instance" then')
        self.assertNotEqual(-1, fn.find('tool:GetAttribute("Cooldown")'), 'tool:GetAttribute("Cooldown")')
        self.assertLess(fn.find('if typeof(tool) ~= "Instance" then'), fn.find('tool:GetAttribute("Cooldown")'), "guard must come before the read")


if __name__ == "__main__":
    unittest.main()
