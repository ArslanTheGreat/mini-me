"""Pass 36 round 8: PickaxeCarry.feelPose strafe and idle drift config reads refuse non-number values"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass36Round08Test(unittest.TestCase):
    def test_round_08_carry_strafe_drift(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        g = 'if type(PickaxeCarry.ACCEL_SWAY) ~= "number" and type(PickaxeCarry.ACCEL_SWAY) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.ACCEL_SWAY = nil", code)
        for read in ("tonumber(PickaxeCarry.ACCEL_SWAY)",):
            pos = code.find(read)
            self.assertNotEqual(-1, pos, read)
            self.assertLess(code.find(g), pos, "ACCEL_SWAY guard must come before the read")
        g = 'if type(PickaxeCarry.STRAFE_LEAN) ~= "number" and type(PickaxeCarry.STRAFE_LEAN) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.STRAFE_LEAN = nil", code)
        for read in ("tonumber(PickaxeCarry.STRAFE_LEAN)",):
            pos = code.find(read)
            self.assertNotEqual(-1, pos, read)
            self.assertLess(code.find(g), pos, "STRAFE_LEAN guard must come before the read")
        g = 'if type(PickaxeCarry.STRAFE_BEND) ~= "number" and type(PickaxeCarry.STRAFE_BEND) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.STRAFE_BEND = nil", code)
        for read in ("tonumber(PickaxeCarry.STRAFE_BEND)",):
            pos = code.find(read)
            self.assertNotEqual(-1, pos, read)
            self.assertLess(code.find(g), pos, "STRAFE_BEND guard must come before the read")
        g = 'if type(PickaxeCarry.STRAFE_RATE) ~= "number" and type(PickaxeCarry.STRAFE_RATE) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.STRAFE_RATE = nil", code)
        for read in ("tonumber(PickaxeCarry.STRAFE_RATE)",):
            pos = code.find(read)
            self.assertNotEqual(-1, pos, read)
            self.assertLess(code.find(g), pos, "STRAFE_RATE guard must come before the read")
        g = 'if type(PickaxeCarry.STRAFE_SWAY) ~= "number" and type(PickaxeCarry.STRAFE_SWAY) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.STRAFE_SWAY = nil", code)
        for read in ("tonumber(PickaxeCarry.STRAFE_SWAY)",):
            pos = code.find(read)
            self.assertNotEqual(-1, pos, read)
            self.assertLess(code.find(g), pos, "STRAFE_SWAY guard must come before the read")
        g = 'if type(PickaxeCarry.STRAFE_BOB) ~= "number" and type(PickaxeCarry.STRAFE_BOB) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.STRAFE_BOB = nil", code)
        for read in ("tonumber(PickaxeCarry.STRAFE_BOB)",):
            pos = code.find(read)
            self.assertNotEqual(-1, pos, read)
            self.assertLess(code.find(g), pos, "STRAFE_BOB guard must come before the read")
        g = 'if type(PickaxeCarry.IDLE_DRIFT_RATE) ~= "number" and type(PickaxeCarry.IDLE_DRIFT_RATE) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.IDLE_DRIFT_RATE = nil", code)
        for read in ("tonumber(PickaxeCarry.IDLE_DRIFT_RATE)",):
            pos = code.find(read)
            self.assertNotEqual(-1, pos, read)
            self.assertLess(code.find(g), pos, "IDLE_DRIFT_RATE guard must come before the read")
        g = 'if type(PickaxeCarry.IDLE_DRIFT) ~= "number" and type(PickaxeCarry.IDLE_DRIFT) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.IDLE_DRIFT = nil", code)
        for read in ("tonumber(PickaxeCarry.IDLE_DRIFT)",):
            pos = code.find(read)
            self.assertNotEqual(-1, pos, read)
            self.assertLess(code.find(g), pos, "IDLE_DRIFT guard must come before the read")


if __name__ == "__main__":
    unittest.main()
