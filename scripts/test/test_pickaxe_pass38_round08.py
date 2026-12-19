"""Pass 38 round 8: PickaxeCarry.feelPose strafe and pivot config reads refuse non-number values"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass38Round08Test(unittest.TestCase):
    def test_round_08_carry_config(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        g = 'if type(PickaxeCarry.STRAFE_STOP) ~= "number" and type(PickaxeCarry.STRAFE_STOP) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.STRAFE_STOP = nil", code)
        pos = code.find('tonumber(PickaxeCarry.STRAFE_STOP)')
        self.assertNotEqual(-1, pos, 'tonumber(PickaxeCarry.STRAFE_STOP)')
        self.assertLess(code.find(g), pos, "guard must come before the read")
        g = 'if type(PickaxeCarry.STRAFE_FLIP) ~= "number" and type(PickaxeCarry.STRAFE_FLIP) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.STRAFE_FLIP = nil", code)
        pos = code.find('tonumber(PickaxeCarry.STRAFE_FLIP)')
        self.assertNotEqual(-1, pos, 'tonumber(PickaxeCarry.STRAFE_FLIP)')
        self.assertLess(code.find(g), pos, "guard must come before the read")
        g = 'if type(PickaxeCarry.STRAFE_PUSH) ~= "number" and type(PickaxeCarry.STRAFE_PUSH) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.STRAFE_PUSH = nil", code)
        pos = code.find('tonumber(PickaxeCarry.STRAFE_PUSH)')
        self.assertNotEqual(-1, pos, 'tonumber(PickaxeCarry.STRAFE_PUSH)')
        self.assertLess(code.find(g), pos, "guard must come before the read")
        g = 'if type(PickaxeCarry.STRAFE_RUN_LEAN) ~= "number" and type(PickaxeCarry.STRAFE_RUN_LEAN) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.STRAFE_RUN_LEAN = nil", code)
        pos = code.find('tonumber(PickaxeCarry.STRAFE_RUN_LEAN)')
        self.assertNotEqual(-1, pos, 'tonumber(PickaxeCarry.STRAFE_RUN_LEAN)')
        self.assertLess(code.find(g), pos, "guard must come before the read")
        g = 'if type(PickaxeCarry.PIVOT_DIP) ~= "number" and type(PickaxeCarry.PIVOT_DIP) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.PIVOT_DIP = nil", code)
        pos = code.find('tonumber(PickaxeCarry.PIVOT_DIP)')
        self.assertNotEqual(-1, pos, 'tonumber(PickaxeCarry.PIVOT_DIP)')
        self.assertLess(code.find(g), pos, "guard must come before the read")


if __name__ == "__main__":
    unittest.main()
