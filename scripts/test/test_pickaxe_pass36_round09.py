"""Pass 36 round 9: PickaxeCarry.motionNow land and fall config reads refuse non-number values"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass36Round09Test(unittest.TestCase):
    def test_round_09_carry_land_and_fall(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function motionNow"):code.index("local function feelPose")]
        g = 'if type(PickaxeCarry.LAND_RECOVER) ~= "number" and type(PickaxeCarry.LAND_RECOVER) ~= "string" then'
        self.assertIn(g, fn)
        self.assertIn("PickaxeCarry.LAND_RECOVER = nil", fn)
        pos = fn.find('tonumber(PickaxeCarry.LAND_RECOVER)')
        self.assertNotEqual(-1, pos, 'tonumber(PickaxeCarry.LAND_RECOVER)')
        self.assertLess(fn.find(g), pos, "guard must come before the read")
        g = 'if type(PickaxeCarry.LAND_HOLD) ~= "number" and type(PickaxeCarry.LAND_HOLD) ~= "string" then'
        self.assertIn(g, fn)
        self.assertIn("PickaxeCarry.LAND_HOLD = nil", fn)
        pos = fn.find('tonumber(PickaxeCarry.LAND_HOLD)')
        self.assertNotEqual(-1, pos, 'tonumber(PickaxeCarry.LAND_HOLD)')
        self.assertLess(fn.find(g), pos, "guard must come before the read")
        g = 'if type(PickaxeCarry.LAND_FALL_MAX) ~= "number" and type(PickaxeCarry.LAND_FALL_MAX) ~= "string" then'
        self.assertIn(g, fn)
        self.assertIn("PickaxeCarry.LAND_FALL_MAX = nil", fn)
        pos = fn.find('tonumber(PickaxeCarry.LAND_FALL_MAX)')
        self.assertNotEqual(-1, pos, 'tonumber(PickaxeCarry.LAND_FALL_MAX)')
        self.assertLess(fn.find(g), pos, "guard must come before the read")
        g = 'if type(PickaxeCarry.LAND_FALL_BOOST) ~= "number" and type(PickaxeCarry.LAND_FALL_BOOST) ~= "string" then'
        self.assertIn(g, fn)
        self.assertIn("PickaxeCarry.LAND_FALL_BOOST = nil", fn)
        pos = fn.find('tonumber(PickaxeCarry.LAND_FALL_BOOST)')
        self.assertNotEqual(-1, pos, 'tonumber(PickaxeCarry.LAND_FALL_BOOST)')
        self.assertLess(fn.find(g), pos, "guard must come before the read")


if __name__ == "__main__":
    unittest.main()
