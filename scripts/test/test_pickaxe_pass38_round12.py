"""Pass 38 round 12: PickaxeCarry.step return hold cuts reads refuse non-number values"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass38Round12Test(unittest.TestCase):
    def test_round_12_carry_config(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        g = 'if type(PickaxeCarry.RETURN_HOLD_MOVE_CUT) ~= "number" and type(PickaxeCarry.RETURN_HOLD_MOVE_CUT) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.RETURN_HOLD_MOVE_CUT = nil", code)
        pos = code.find('tonumber(PickaxeCarry.RETURN_HOLD_MOVE_CUT)')
        self.assertNotEqual(-1, pos, 'tonumber(PickaxeCarry.RETURN_HOLD_MOVE_CUT)')
        self.assertLess(code.find(g), pos, "guard must come before the read")
        g = 'if type(PickaxeCarry.RETURN_HOLD_STRAFE_CUT) ~= "number" and type(PickaxeCarry.RETURN_HOLD_STRAFE_CUT) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.RETURN_HOLD_STRAFE_CUT = nil", code)
        pos = code.find('tonumber(PickaxeCarry.RETURN_HOLD_STRAFE_CUT)')
        self.assertNotEqual(-1, pos, 'tonumber(PickaxeCarry.RETURN_HOLD_STRAFE_CUT)')
        self.assertLess(code.find(g), pos, "guard must come before the read")
        g = 'if type(PickaxeCarry.RETURN_HOLD_BACK_CUT) ~= "number" and type(PickaxeCarry.RETURN_HOLD_BACK_CUT) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.RETURN_HOLD_BACK_CUT = nil", code)
        pos = code.find('tonumber(PickaxeCarry.RETURN_HOLD_BACK_CUT)')
        self.assertNotEqual(-1, pos, 'tonumber(PickaxeCarry.RETURN_HOLD_BACK_CUT)')
        self.assertLess(code.find(g), pos, "guard must come before the read")


if __name__ == "__main__":
    unittest.main()
