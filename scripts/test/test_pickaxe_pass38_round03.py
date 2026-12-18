"""Pass 38 round 3: PickaxeCarry.motionNow walk push and stop blends reads refuse non-number values"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass38Round03Test(unittest.TestCase):
    def test_round_03_carry_config(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        g = 'if type(PickaxeCarry.WALK_PUSH_BLEND) ~= "number" and type(PickaxeCarry.WALK_PUSH_BLEND) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.WALK_PUSH_BLEND = nil", code)
        pos = code.find('tonumber(PickaxeCarry.WALK_PUSH_BLEND)')
        self.assertNotEqual(-1, pos, 'tonumber(PickaxeCarry.WALK_PUSH_BLEND)')
        self.assertLess(code.find(g), pos, "guard must come before the read")
        g = 'if type(PickaxeCarry.WALK_STOP_BLEND) ~= "number" and type(PickaxeCarry.WALK_STOP_BLEND) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.WALK_STOP_BLEND = nil", code)
        pos = code.find('tonumber(PickaxeCarry.WALK_STOP_BLEND)')
        self.assertNotEqual(-1, pos, 'tonumber(PickaxeCarry.WALK_STOP_BLEND)')
        self.assertLess(code.find(g), pos, "guard must come before the read")


if __name__ == "__main__":
    unittest.main()
