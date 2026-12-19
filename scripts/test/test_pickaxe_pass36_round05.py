"""Pass 36 round 5: PickaxeCarry.motionNow turn and pivot config reads refuse non-number values"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass36Round05Test(unittest.TestCase):
    def test_round_05_carry_turn_pivot(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        g = 'if type(PickaxeCarry.TURN_BLEND) ~= "number" and type(PickaxeCarry.TURN_BLEND) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.TURN_BLEND = nil", code)
        for read in ("tonumber(PickaxeCarry.TURN_BLEND)",):
            pos = code.find(read)
            self.assertNotEqual(-1, pos, read)
            self.assertLess(code.find(g), pos, "TURN_BLEND guard must come before the read")
        g = 'if type(PickaxeCarry.TURN_DEADZONE) ~= "number" and type(PickaxeCarry.TURN_DEADZONE) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.TURN_DEADZONE = nil", code)
        for read in ("tonumber(PickaxeCarry.TURN_DEADZONE)",):
            pos = code.find(read)
            self.assertNotEqual(-1, pos, read)
            self.assertLess(code.find(g), pos, "TURN_DEADZONE guard must come before the read")
        g = 'if type(PickaxeCarry.TURN_LEAD_BLEND) ~= "number" and type(PickaxeCarry.TURN_LEAD_BLEND) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.TURN_LEAD_BLEND = nil", code)
        for read in ("tonumber(PickaxeCarry.TURN_LEAD_BLEND)",):
            pos = code.find(read)
            self.assertNotEqual(-1, pos, read)
            self.assertLess(code.find(g), pos, "TURN_LEAD_BLEND guard must come before the read")
        g = 'if type(PickaxeCarry.TURN_EXIT_BLEND) ~= "number" and type(PickaxeCarry.TURN_EXIT_BLEND) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.TURN_EXIT_BLEND = nil", code)
        for read in ("tonumber(PickaxeCarry.TURN_EXIT_BLEND)",):
            pos = code.find(read)
            self.assertNotEqual(-1, pos, read)
            self.assertLess(code.find(g), pos, "TURN_EXIT_BLEND guard must come before the read")
        g = 'if type(PickaxeCarry.TURN_START_BLEND) ~= "number" and type(PickaxeCarry.TURN_START_BLEND) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.TURN_START_BLEND = nil", code)
        for read in ("tonumber(PickaxeCarry.TURN_START_BLEND)",):
            pos = code.find(read)
            self.assertNotEqual(-1, pos, read)
            self.assertLess(code.find(g), pos, "TURN_START_BLEND guard must come before the read")
        g = 'if type(PickaxeCarry.PIVOT_AT) ~= "number" and type(PickaxeCarry.PIVOT_AT) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.PIVOT_AT = nil", code)
        for read in ("tonumber(PickaxeCarry.PIVOT_AT)",):
            pos = code.find(read)
            self.assertNotEqual(-1, pos, read)
            self.assertLess(code.find(g), pos, "PIVOT_AT guard must come before the read")
        g = 'if type(PickaxeCarry.PIVOT_BLEND) ~= "number" and type(PickaxeCarry.PIVOT_BLEND) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.PIVOT_BLEND = nil", code)
        for read in ("tonumber(PickaxeCarry.PIVOT_BLEND)",):
            pos = code.find(read)
            self.assertNotEqual(-1, pos, read)
            self.assertLess(code.find(g), pos, "PIVOT_BLEND guard must come before the read")
        g = 'if type(PickaxeCarry.PIVOT_RECOVER) ~= "number" and type(PickaxeCarry.PIVOT_RECOVER) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.PIVOT_RECOVER = nil", code)
        for read in ("tonumber(PickaxeCarry.PIVOT_RECOVER)",):
            pos = code.find(read)
            self.assertNotEqual(-1, pos, read)
            self.assertLess(code.find(g), pos, "PIVOT_RECOVER guard must come before the read")


if __name__ == "__main__":
    unittest.main()
