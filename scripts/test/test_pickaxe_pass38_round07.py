"""Pass 38 round 7: PickaxeCarry.feelPose turn run, exit and start config reads refuse non-number values"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass38Round07Test(unittest.TestCase):
    def test_round_07_carry_config(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        g = 'if type(PickaxeCarry.TURN_RUN_SWAY) ~= "number" and type(PickaxeCarry.TURN_RUN_SWAY) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.TURN_RUN_SWAY = nil", code)
        pos = code.find('tonumber(PickaxeCarry.TURN_RUN_SWAY)')
        self.assertNotEqual(-1, pos, 'tonumber(PickaxeCarry.TURN_RUN_SWAY)')
        self.assertLess(code.find(g), pos, "guard must come before the read")
        g = 'if type(PickaxeCarry.TURN_EXIT) ~= "number" and type(PickaxeCarry.TURN_EXIT) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.TURN_EXIT = nil", code)
        pos = code.find('tonumber(PickaxeCarry.TURN_EXIT)')
        self.assertNotEqual(-1, pos, 'tonumber(PickaxeCarry.TURN_EXIT)')
        self.assertLess(code.find(g), pos, "guard must come before the read")
        g = 'if type(PickaxeCarry.TURN_EXIT_RUN) ~= "number" and type(PickaxeCarry.TURN_EXIT_RUN) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.TURN_EXIT_RUN = nil", code)
        pos = code.find('tonumber(PickaxeCarry.TURN_EXIT_RUN)')
        self.assertNotEqual(-1, pos, 'tonumber(PickaxeCarry.TURN_EXIT_RUN)')
        self.assertLess(code.find(g), pos, "guard must come before the read")
        g = 'if type(PickaxeCarry.TURN_START) ~= "number" and type(PickaxeCarry.TURN_START) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.TURN_START = nil", code)
        pos = code.find('tonumber(PickaxeCarry.TURN_START)')
        self.assertNotEqual(-1, pos, 'tonumber(PickaxeCarry.TURN_START)')
        self.assertLess(code.find(g), pos, "guard must come before the read")


if __name__ == "__main__":
    unittest.main()
