"""Pass 38 round 10: PickaxeCarry.feelPose land sway, rebound, shift and settle config reads refuse non-number values"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass38Round10Test(unittest.TestCase):
    def test_round_10_carry_config(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        g = 'if type(PickaxeCarry.LAND_STRAFE_SWAY) ~= "number" and type(PickaxeCarry.LAND_STRAFE_SWAY) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.LAND_STRAFE_SWAY = nil", code)
        pos = code.find('tonumber(PickaxeCarry.LAND_STRAFE_SWAY)')
        self.assertNotEqual(-1, pos, 'tonumber(PickaxeCarry.LAND_STRAFE_SWAY)')
        self.assertLess(code.find(g), pos, "guard must come before the read")
        g = 'if type(PickaxeCarry.LAND_REBOUND) ~= "number" and type(PickaxeCarry.LAND_REBOUND) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.LAND_REBOUND = nil", code)
        pos = code.find('tonumber(PickaxeCarry.LAND_REBOUND)')
        self.assertNotEqual(-1, pos, 'tonumber(PickaxeCarry.LAND_REBOUND)')
        self.assertLess(code.find(g), pos, "guard must come before the read")
        g = 'if type(PickaxeCarry.LAND_REBOUND_MOVE_CUT) ~= "number" and type(PickaxeCarry.LAND_REBOUND_MOVE_CUT) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.LAND_REBOUND_MOVE_CUT = nil", code)
        pos = code.find('tonumber(PickaxeCarry.LAND_REBOUND_MOVE_CUT)')
        self.assertNotEqual(-1, pos, 'tonumber(PickaxeCarry.LAND_REBOUND_MOVE_CUT)')
        self.assertLess(code.find(g), pos, "guard must come before the read")
        g = 'if type(PickaxeCarry.SHIFT_DIP) ~= "number" and type(PickaxeCarry.SHIFT_DIP) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.SHIFT_DIP = nil", code)
        pos = code.find('tonumber(PickaxeCarry.SHIFT_DIP)')
        self.assertNotEqual(-1, pos, 'tonumber(PickaxeCarry.SHIFT_DIP)')
        self.assertLess(code.find(g), pos, "guard must come before the read")
        g = 'if type(PickaxeCarry.SETTLE_DIP) ~= "number" and type(PickaxeCarry.SETTLE_DIP) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.SETTLE_DIP = nil", code)
        pos = code.find('tonumber(PickaxeCarry.SETTLE_DIP)')
        self.assertNotEqual(-1, pos, 'tonumber(PickaxeCarry.SETTLE_DIP)')
        self.assertLess(code.find(g), pos, "guard must come before the read")
        g = 'if type(PickaxeCarry.WALK_STOP) ~= "number" and type(PickaxeCarry.WALK_STOP) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.WALK_STOP = nil", code)
        pos = code.find('tonumber(PickaxeCarry.WALK_STOP)')
        self.assertNotEqual(-1, pos, 'tonumber(PickaxeCarry.WALK_STOP)')
        self.assertLess(code.find(g), pos, "guard must come before the read")
        g = 'if type(PickaxeCarry.RUN_STOP) ~= "number" and type(PickaxeCarry.RUN_STOP) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.RUN_STOP = nil", code)
        pos = code.find('tonumber(PickaxeCarry.RUN_STOP)')
        self.assertNotEqual(-1, pos, 'tonumber(PickaxeCarry.RUN_STOP)')
        self.assertLess(code.find(g), pos, "guard must come before the read")


if __name__ == "__main__":
    unittest.main()
