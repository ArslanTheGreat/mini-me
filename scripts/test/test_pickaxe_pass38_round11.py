"""Pass 38 round 11: PickaxeCarry.step drop, lean, lift and timing config reads refuse non-number values"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass38Round11Test(unittest.TestCase):
    def test_round_11_carry_config(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        g = 'if type(PickaxeCarry.DROP_BLEND) ~= "number" and type(PickaxeCarry.DROP_BLEND) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.DROP_BLEND = nil", code)
        pos = code.find('tonumber(PickaxeCarry.DROP_BLEND)')
        self.assertNotEqual(-1, pos, 'tonumber(PickaxeCarry.DROP_BLEND)')
        self.assertLess(code.find(g), pos, "guard must come before the read")
        g = 'if type(PickaxeCarry.LEAN_BLEND) ~= "number" and type(PickaxeCarry.LEAN_BLEND) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.LEAN_BLEND = nil", code)
        pos = code.find('tonumber(PickaxeCarry.LEAN_BLEND)')
        self.assertNotEqual(-1, pos, 'tonumber(PickaxeCarry.LEAN_BLEND)')
        self.assertLess(code.find(g), pos, "guard must come before the read")
        g = 'if type(PickaxeCarry.SWING_LIFT_BLEND) ~= "number" and type(PickaxeCarry.SWING_LIFT_BLEND) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.SWING_LIFT_BLEND = nil", code)
        pos = code.find('tonumber(PickaxeCarry.SWING_LIFT_BLEND)')
        self.assertNotEqual(-1, pos, 'tonumber(PickaxeCarry.SWING_LIFT_BLEND)')
        self.assertLess(code.find(g), pos, "guard must come before the read")
        g = 'if type(PickaxeCarry.OFF_BLEND_SECONDS) ~= "number" and type(PickaxeCarry.OFF_BLEND_SECONDS) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.OFF_BLEND_SECONDS = nil", code)
        pos = code.find('tonumber(PickaxeCarry.OFF_BLEND_SECONDS)')
        self.assertNotEqual(-1, pos, 'tonumber(PickaxeCarry.OFF_BLEND_SECONDS)')
        self.assertLess(code.find(g), pos, "guard must come before the read")
        g = 'if type(PickaxeCarry.RETURN_BLEND_SECONDS) ~= "number" and type(PickaxeCarry.RETURN_BLEND_SECONDS) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.RETURN_BLEND_SECONDS = nil", code)
        pos = code.find('tonumber(PickaxeCarry.RETURN_BLEND_SECONDS)')
        self.assertNotEqual(-1, pos, 'tonumber(PickaxeCarry.RETURN_BLEND_SECONDS)')
        self.assertLess(code.find(g), pos, "guard must come before the read")
        g = 'if type(PickaxeCarry.WEIGHT_SNAP) ~= "number" and type(PickaxeCarry.WEIGHT_SNAP) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.WEIGHT_SNAP = nil", code)
        pos = code.find('tonumber(PickaxeCarry.WEIGHT_SNAP)')
        self.assertNotEqual(-1, pos, 'tonumber(PickaxeCarry.WEIGHT_SNAP)')
        self.assertLess(code.find(g), pos, "guard must come before the read")


if __name__ == "__main__":
    unittest.main()
