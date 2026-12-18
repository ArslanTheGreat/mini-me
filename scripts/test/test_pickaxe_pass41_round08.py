"""Pass 41 round 8: ToolInput.handleOf refuses a non-Instance tool"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass41Round08Test(unittest.TestCase):
    def test_round_08(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/ToolInput.luau").read_text(encoding="utf-8"))
        fn = code[code.index('local function handleOf'):code.index('local function showLantern')]
        self.assertIn('if typeof(tool) ~= "Instance" then', fn)
        self.assertIn('return nil', fn)
        self.assertNotEqual(-1, fn.find('if typeof(tool) ~= "Instance" then'), 'if typeof(tool) ~= "Instance" then')
        self.assertNotEqual(-1, fn.find('tool:FindFirstChild("Handle")'), 'tool:FindFirstChild("Handle")')
        self.assertLess(fn.find('if typeof(tool) ~= "Instance" then'), fn.find('tool:FindFirstChild("Handle")'), "guard must come before the read")


if __name__ == "__main__":
    unittest.main()
