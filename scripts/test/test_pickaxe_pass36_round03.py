"""Pass 36 round 3: PickaxeCarry.motionNow accel, speed and motion blend config reads refuse non-number values"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass36Round03Test(unittest.TestCase):
    def test_round_03_carry_accel(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function motionNow"):code.index("local function feelPose")]
        g = 'if type(PickaxeCarry.ACCEL_SPEED) ~= "number" and type(PickaxeCarry.ACCEL_SPEED) ~= "string" then'
        self.assertIn(g, fn)
        self.assertIn("PickaxeCarry.ACCEL_SPEED = nil", fn)
        pos = fn.find('tonumber(PickaxeCarry.ACCEL_SPEED)')
        self.assertNotEqual(-1, pos, 'tonumber(PickaxeCarry.ACCEL_SPEED)')
        self.assertLess(fn.find(g), pos, "guard must come before the read")
        g = 'if type(PickaxeCarry.ACCEL_DEADZONE) ~= "number" and type(PickaxeCarry.ACCEL_DEADZONE) ~= "string" then'
        self.assertIn(g, fn)
        self.assertIn("PickaxeCarry.ACCEL_DEADZONE = nil", fn)
        pos = fn.find('tonumber(PickaxeCarry.ACCEL_DEADZONE)')
        self.assertNotEqual(-1, pos, 'tonumber(PickaxeCarry.ACCEL_DEADZONE)')
        self.assertLess(fn.find(g), pos, "guard must come before the read")
        g = 'if type(PickaxeCarry.ACCEL_BLEND) ~= "number" and type(PickaxeCarry.ACCEL_BLEND) ~= "string" then'
        self.assertIn(g, fn)
        self.assertIn("PickaxeCarry.ACCEL_BLEND = nil", fn)
        pos = fn.find('tonumber(PickaxeCarry.ACCEL_BLEND)')
        self.assertNotEqual(-1, pos, 'tonumber(PickaxeCarry.ACCEL_BLEND)')
        self.assertLess(fn.find(g), pos, "guard must come before the read")
        g = 'if type(PickaxeCarry.WALK_SPEED) ~= "number" and type(PickaxeCarry.WALK_SPEED) ~= "string" then'
        self.assertIn(g, fn)
        self.assertIn("PickaxeCarry.WALK_SPEED = nil", fn)
        pos = fn.find('tonumber(PickaxeCarry.WALK_SPEED)')
        self.assertNotEqual(-1, pos, 'tonumber(PickaxeCarry.WALK_SPEED)')
        self.assertLess(fn.find(g), pos, "guard must come before the read")
        g = 'if type(PickaxeCarry.SPRINT_SPEED) ~= "number" and type(PickaxeCarry.SPRINT_SPEED) ~= "string" then'
        self.assertIn(g, fn)
        self.assertIn("PickaxeCarry.SPRINT_SPEED = nil", fn)
        pos = fn.find('tonumber(PickaxeCarry.SPRINT_SPEED)')
        self.assertNotEqual(-1, pos, 'tonumber(PickaxeCarry.SPRINT_SPEED)')
        self.assertLess(fn.find(g), pos, "guard must come before the read")
        g = 'if type(PickaxeCarry.MOTION_BLEND) ~= "number" and type(PickaxeCarry.MOTION_BLEND) ~= "string" then'
        self.assertIn(g, fn)
        self.assertIn("PickaxeCarry.MOTION_BLEND = nil", fn)
        pos = fn.find('tonumber(PickaxeCarry.MOTION_BLEND)')
        self.assertNotEqual(-1, pos, 'tonumber(PickaxeCarry.MOTION_BLEND)')
        self.assertLess(fn.find(g), pos, "guard must come before the read")
        g = 'if type(PickaxeCarry.AIR_BLEND) ~= "number" and type(PickaxeCarry.AIR_BLEND) ~= "string" then'
        self.assertIn(g, fn)
        self.assertIn("PickaxeCarry.AIR_BLEND = nil", fn)
        pos = fn.find('tonumber(PickaxeCarry.AIR_BLEND)')
        self.assertNotEqual(-1, pos, 'tonumber(PickaxeCarry.AIR_BLEND)')
        self.assertLess(fn.find(g), pos, "guard must come before the read")
        g = 'if type(PickaxeCarry.RUN_BLEND) ~= "number" and type(PickaxeCarry.RUN_BLEND) ~= "string" then'
        self.assertIn(g, fn)
        self.assertIn("PickaxeCarry.RUN_BLEND = nil", fn)
        pos = fn.find('tonumber(PickaxeCarry.RUN_BLEND)')
        self.assertNotEqual(-1, pos, 'tonumber(PickaxeCarry.RUN_BLEND)')
        self.assertLess(fn.find(g), pos, "guard must come before the read")


if __name__ == "__main__":
    unittest.main()
