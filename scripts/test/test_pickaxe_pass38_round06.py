"""Pass 38 round 6: PickaxeCarry.feelPose idle, air and turn base config reads refuse non-number values"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass38Round06Test(unittest.TestCase):
    def test_round_06_carry_config(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        g = 'if type(PickaxeCarry.IDLE_DRIFT_BEND) ~= "number" and type(PickaxeCarry.IDLE_DRIFT_BEND) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.IDLE_DRIFT_BEND = nil", code)
        pos = code.find('tonumber(PickaxeCarry.IDLE_DRIFT_BEND)')
        self.assertNotEqual(-1, pos, 'tonumber(PickaxeCarry.IDLE_DRIFT_BEND)')
        self.assertLess(code.find(g), pos, "guard must come before the read")
        g = 'if type(PickaxeCarry.IDLE_DRIFT_MOVE_CUT) ~= "number" and type(PickaxeCarry.IDLE_DRIFT_MOVE_CUT) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.IDLE_DRIFT_MOVE_CUT = nil", code)
        pos = code.find('tonumber(PickaxeCarry.IDLE_DRIFT_MOVE_CUT)')
        self.assertNotEqual(-1, pos, 'tonumber(PickaxeCarry.IDLE_DRIFT_MOVE_CUT)')
        self.assertLess(code.find(g), pos, "guard must come before the read")
        g = 'if type(PickaxeCarry.AIR_STRAFE_CUT) ~= "number" and type(PickaxeCarry.AIR_STRAFE_CUT) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.AIR_STRAFE_CUT = nil", code)
        pos = code.find('tonumber(PickaxeCarry.AIR_STRAFE_CUT)')
        self.assertNotEqual(-1, pos, 'tonumber(PickaxeCarry.AIR_STRAFE_CUT)')
        self.assertLess(code.find(g), pos, "guard must come before the read")
        g = 'if type(PickaxeCarry.AIR_STRAFE_LEAN) ~= "number" and type(PickaxeCarry.AIR_STRAFE_LEAN) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.AIR_STRAFE_LEAN = nil", code)
        pos = code.find('tonumber(PickaxeCarry.AIR_STRAFE_LEAN)')
        self.assertNotEqual(-1, pos, 'tonumber(PickaxeCarry.AIR_STRAFE_LEAN)')
        self.assertLess(code.find(g), pos, "guard must come before the read")
        g = 'if type(PickaxeCarry.BACK_PULL) ~= "number" and type(PickaxeCarry.BACK_PULL) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.BACK_PULL = nil", code)
        pos = code.find('tonumber(PickaxeCarry.BACK_PULL)')
        self.assertNotEqual(-1, pos, 'tonumber(PickaxeCarry.BACK_PULL)')
        self.assertLess(code.find(g), pos, "guard must come before the read")
        g = 'if type(PickaxeCarry.TURN_SWAY) ~= "number" and type(PickaxeCarry.TURN_SWAY) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.TURN_SWAY = nil", code)
        pos = code.find('tonumber(PickaxeCarry.TURN_SWAY)')
        self.assertNotEqual(-1, pos, 'tonumber(PickaxeCarry.TURN_SWAY)')
        self.assertLess(code.find(g), pos, "guard must come before the read")
        g = 'if type(PickaxeCarry.TURN_HEAD) ~= "number" and type(PickaxeCarry.TURN_HEAD) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.TURN_HEAD = nil", code)
        pos = code.find('tonumber(PickaxeCarry.TURN_HEAD)')
        self.assertNotEqual(-1, pos, 'tonumber(PickaxeCarry.TURN_HEAD)')
        self.assertLess(code.find(g), pos, "guard must come before the read")


if __name__ == "__main__":
    unittest.main()
