"""Pass 38 round 14: OreNodes.folders refuses a non-Instance root"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass38Round14Test(unittest.TestCase):
    def test_round_14(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/OreNodes.luau").read_text(encoding="utf-8"))
        fn = code[code.index('function OreNodes.folders'):code.index('local function validCount')]
        self.assertIn('if typeof(parent) ~= "Instance" then', fn)
        self.assertIn('parent = workspace', fn)
        self.assertNotEqual(-1, fn.find('if typeof(parent) ~= "Instance" then'), 'if typeof(parent) ~= "Instance" then')
        self.assertNotEqual(-1, fn.find('parent:GetChildren()'), 'parent:GetChildren()')
        self.assertLess(fn.find('if typeof(parent) ~= "Instance" then'), fn.find('parent:GetChildren()'), "guard must come before the read")


if __name__ == "__main__":
    unittest.main()
