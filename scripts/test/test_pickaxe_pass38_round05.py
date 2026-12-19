"""Pass 38 round 5: PickaxeCarry.feelPose sprint, air, back and turn lift config reads refuse non-number values"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass38Round05Test(unittest.TestCase):
    def test_round_05_carry_config(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        g = 'if type(PickaxeCarry.SPRINT_HEAD_DROP) ~= "number" and type(PickaxeCarry.SPRINT_HEAD_DROP) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.SPRINT_HEAD_DROP = nil", code)
        pos = code.find('tonumber(PickaxeCarry.SPRINT_HEAD_DROP)')
        self.assertNotEqual(-1, pos, 'tonumber(PickaxeCarry.SPRINT_HEAD_DROP)')
        self.assertLess(code.find(g), pos, "guard must come before the read")
        g = 'if type(PickaxeCarry.AIR_RISE_HEAD) ~= "number" and type(PickaxeCarry.AIR_RISE_HEAD) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.AIR_RISE_HEAD = nil", code)
        pos = code.find('tonumber(PickaxeCarry.AIR_RISE_HEAD)')
        self.assertNotEqual(-1, pos, 'tonumber(PickaxeCarry.AIR_RISE_HEAD)')
        self.assertLess(code.find(g), pos, "guard must come before the read")
        g = 'if type(PickaxeCarry.BACK_START) ~= "number" and type(PickaxeCarry.BACK_START) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.BACK_START = nil", code)
        pos = code.find('tonumber(PickaxeCarry.BACK_START)')
        self.assertNotEqual(-1, pos, 'tonumber(PickaxeCarry.BACK_START)')
        self.assertLess(code.find(g), pos, "guard must come before the read")
        g = 'if type(PickaxeCarry.BACK_SETTLE) ~= "number" and type(PickaxeCarry.BACK_SETTLE) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.BACK_SETTLE = nil", code)
        pos = code.find('tonumber(PickaxeCarry.BACK_SETTLE)')
        self.assertNotEqual(-1, pos, 'tonumber(PickaxeCarry.BACK_SETTLE)')
        self.assertLess(code.find(g), pos, "guard must come before the read")
        g = 'if type(PickaxeCarry.TURN_LEAD) ~= "number" and type(PickaxeCarry.TURN_LEAD) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.TURN_LEAD = nil", code)
        pos = code.find('tonumber(PickaxeCarry.TURN_LEAD)')
        self.assertNotEqual(-1, pos, 'tonumber(PickaxeCarry.TURN_LEAD)')
        self.assertLess(code.find(g), pos, "guard must come before the read")


if __name__ == "__main__":
    unittest.main()
