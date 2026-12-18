"""Pass 36 round 10: PickaxeCarry.motionNow strafe, back and turn speed config reads refuse non-number values"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass36Round10Test(unittest.TestCase):
    def test_round_10_carry_strafe(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function motionNow"):code.index("local function feelPose")]
        g = 'if type(PickaxeCarry.STRAFE_SPEED) ~= "number" and type(PickaxeCarry.STRAFE_SPEED) ~= "string" then'
        self.assertIn(g, fn)
        self.assertIn("PickaxeCarry.STRAFE_SPEED = nil", fn)
        pos = fn.find('tonumber(PickaxeCarry.STRAFE_SPEED)')
        self.assertNotEqual(-1, pos, 'tonumber(PickaxeCarry.STRAFE_SPEED)')
        self.assertLess(fn.find(g), pos, "guard must come before the read")
        g = 'if type(PickaxeCarry.STRAFE_BLEND) ~= "number" and type(PickaxeCarry.STRAFE_BLEND) ~= "string" then'
        self.assertIn(g, fn)
        self.assertIn("PickaxeCarry.STRAFE_BLEND = nil", fn)
        pos = fn.find('tonumber(PickaxeCarry.STRAFE_BLEND)')
        self.assertNotEqual(-1, pos, 'tonumber(PickaxeCarry.STRAFE_BLEND)')
        self.assertLess(fn.find(g), pos, "guard must come before the read")
        g = 'if type(PickaxeCarry.STRAFE_DEADZONE) ~= "number" and type(PickaxeCarry.STRAFE_DEADZONE) ~= "string" then'
        self.assertIn(g, fn)
        self.assertIn("PickaxeCarry.STRAFE_DEADZONE = nil", fn)
        pos = fn.find('tonumber(PickaxeCarry.STRAFE_DEADZONE)')
        self.assertNotEqual(-1, pos, 'tonumber(PickaxeCarry.STRAFE_DEADZONE)')
        self.assertLess(fn.find(g), pos, "guard must come before the read")
        g = 'if type(PickaxeCarry.STRAFE_FLIP_BLEND) ~= "number" and type(PickaxeCarry.STRAFE_FLIP_BLEND) ~= "string" then'
        self.assertIn(g, fn)
        self.assertIn("PickaxeCarry.STRAFE_FLIP_BLEND = nil", fn)
        pos = fn.find('tonumber(PickaxeCarry.STRAFE_FLIP_BLEND)')
        self.assertNotEqual(-1, pos, 'tonumber(PickaxeCarry.STRAFE_FLIP_BLEND)')
        self.assertLess(fn.find(g), pos, "guard must come before the read")
        g = 'if type(PickaxeCarry.STRAFE_STOP_BLEND) ~= "number" and type(PickaxeCarry.STRAFE_STOP_BLEND) ~= "string" then'
        self.assertIn(g, fn)
        self.assertIn("PickaxeCarry.STRAFE_STOP_BLEND = nil", fn)
        pos = fn.find('tonumber(PickaxeCarry.STRAFE_STOP_BLEND)')
        self.assertNotEqual(-1, pos, 'tonumber(PickaxeCarry.STRAFE_STOP_BLEND)')
        self.assertLess(fn.find(g), pos, "guard must come before the read")
        g = 'if type(PickaxeCarry.STRAFE_PUSH_BLEND) ~= "number" and type(PickaxeCarry.STRAFE_PUSH_BLEND) ~= "string" then'
        self.assertIn(g, fn)
        self.assertIn("PickaxeCarry.STRAFE_PUSH_BLEND = nil", fn)
        pos = fn.find('tonumber(PickaxeCarry.STRAFE_PUSH_BLEND)')
        self.assertNotEqual(-1, pos, 'tonumber(PickaxeCarry.STRAFE_PUSH_BLEND)')
        self.assertLess(fn.find(g), pos, "guard must come before the read")
        g = 'if type(PickaxeCarry.BACK_SPEED) ~= "number" and type(PickaxeCarry.BACK_SPEED) ~= "string" then'
        self.assertIn(g, fn)
        self.assertIn("PickaxeCarry.BACK_SPEED = nil", fn)
        pos = fn.find('tonumber(PickaxeCarry.BACK_SPEED)')
        self.assertNotEqual(-1, pos, 'tonumber(PickaxeCarry.BACK_SPEED)')
        self.assertLess(fn.find(g), pos, "guard must come before the read")
        g = 'if type(PickaxeCarry.BACK_BLEND) ~= "number" and type(PickaxeCarry.BACK_BLEND) ~= "string" then'
        self.assertIn(g, fn)
        self.assertIn("PickaxeCarry.BACK_BLEND = nil", fn)
        pos = fn.find('tonumber(PickaxeCarry.BACK_BLEND)')
        self.assertNotEqual(-1, pos, 'tonumber(PickaxeCarry.BACK_BLEND)')
        self.assertLess(fn.find(g), pos, "guard must come before the read")
        g = 'if type(PickaxeCarry.BACK_START_BLEND) ~= "number" and type(PickaxeCarry.BACK_START_BLEND) ~= "string" then'
        self.assertIn(g, fn)
        self.assertIn("PickaxeCarry.BACK_START_BLEND = nil", fn)
        pos = fn.find('tonumber(PickaxeCarry.BACK_START_BLEND)')
        self.assertNotEqual(-1, pos, 'tonumber(PickaxeCarry.BACK_START_BLEND)')
        self.assertLess(fn.find(g), pos, "guard must come before the read")
        g = 'if type(PickaxeCarry.BACK_SETTLE_BLEND) ~= "number" and type(PickaxeCarry.BACK_SETTLE_BLEND) ~= "string" then'
        self.assertIn(g, fn)
        self.assertIn("PickaxeCarry.BACK_SETTLE_BLEND = nil", fn)
        pos = fn.find('tonumber(PickaxeCarry.BACK_SETTLE_BLEND)')
        self.assertNotEqual(-1, pos, 'tonumber(PickaxeCarry.BACK_SETTLE_BLEND)')
        self.assertLess(fn.find(g), pos, "guard must come before the read")
        g = 'if type(PickaxeCarry.TURN_SPEED) ~= "number" and type(PickaxeCarry.TURN_SPEED) ~= "string" then'
        self.assertIn(g, fn)
        self.assertIn("PickaxeCarry.TURN_SPEED = nil", fn)
        pos = fn.find('tonumber(PickaxeCarry.TURN_SPEED)')
        self.assertNotEqual(-1, pos, 'tonumber(PickaxeCarry.TURN_SPEED)')
        self.assertLess(fn.find(g), pos, "guard must come before the read")


if __name__ == "__main__":
    unittest.main()
