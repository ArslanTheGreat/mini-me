"""Pass 41 round 20: PickaxeJuiceClient.seamNear refuses a non-Vector3 hit position"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass41Round20Test(unittest.TestCase):
    def test_round_20(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index('local function seamNear'):code.index('local function criticalColour')]
        self.assertIn('if typeof(at) ~= "Vector3" then', fn)
        self.assertIn('return nil', fn)
        self.assertNotEqual(-1, fn.find('if typeof(at) ~= "Vector3" then'), 'if typeof(at) ~= "Vector3" then')
        self.assertNotEqual(-1, fn.find('(entry.point - at)'), '(entry.point - at)')
        self.assertLess(fn.find('if typeof(at) ~= "Vector3" then'), fn.find('(entry.point - at)'), "guard must come before the read")


if __name__ == "__main__":
    unittest.main()
