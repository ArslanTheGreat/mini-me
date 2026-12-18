"""Pass 38 round 1: PickaxeCarry.motionNow travel and turn-snap config reads refuse non-number values"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass38Round01Test(unittest.TestCase):
    def test_round_01_carry_config(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        g = 'if type(PickaxeCarry.TELEPORT_DIST) ~= "number" and type(PickaxeCarry.TELEPORT_DIST) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.TELEPORT_DIST = nil", code)
        pos = code.find('tonumber(PickaxeCarry.TELEPORT_DIST)')
        self.assertNotEqual(-1, pos, 'tonumber(PickaxeCarry.TELEPORT_DIST)')
        self.assertLess(code.find(g), pos, "guard must come before the read")
        g = 'if type(PickaxeCarry.TURN_SNAP_DEG) ~= "number" and type(PickaxeCarry.TURN_SNAP_DEG) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.TURN_SNAP_DEG = nil", code)
        pos = code.find('tonumber(PickaxeCarry.TURN_SNAP_DEG)')
        self.assertNotEqual(-1, pos, 'tonumber(PickaxeCarry.TURN_SNAP_DEG)')
        self.assertLess(code.find(g), pos, "guard must come before the read")


if __name__ == "__main__":
    unittest.main()
