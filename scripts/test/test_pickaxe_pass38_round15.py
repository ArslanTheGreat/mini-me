"""Pass 38 round 15: OreNodes.dress refuses a non-Instance node"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass38Round15Test(unittest.TestCase):
    def test_round_15(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/OreNodes.luau").read_text(encoding="utf-8"))
        fn = code[code.index('function OreNodes.dress'):code.index('function OreNodes.start')]
        self.assertIn('if typeof(node) ~= "Instance" then', fn)
        self.assertIn('return ""', fn)
        self.assertNotEqual(-1, fn.find('if typeof(node) ~= "Instance" then'), 'if typeof(node) ~= "Instance" then')
        self.assertNotEqual(-1, fn.find('node:GetAttribute("Grade")'), 'node:GetAttribute("Grade")')
        self.assertLess(fn.find('if typeof(node) ~= "Instance" then'), fn.find('node:GetAttribute("Grade")'), "guard must come before the read")


if __name__ == "__main__":
    unittest.main()
