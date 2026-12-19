"""Pass 38 round 4: PickaxeCarry.motionNow run push and stop blends reads refuse non-number values"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass38Round04Test(unittest.TestCase):
    def test_round_04_carry_config(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        g = 'if type(PickaxeCarry.RUN_PUSH_BLEND) ~= "number" and type(PickaxeCarry.RUN_PUSH_BLEND) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.RUN_PUSH_BLEND = nil", code)
        pos = code.find('tonumber(PickaxeCarry.RUN_PUSH_BLEND)')
        self.assertNotEqual(-1, pos, 'tonumber(PickaxeCarry.RUN_PUSH_BLEND)')
        self.assertLess(code.find(g), pos, "guard must come before the read")
        g = 'if type(PickaxeCarry.RUN_STOP_BLEND) ~= "number" and type(PickaxeCarry.RUN_STOP_BLEND) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.RUN_STOP_BLEND = nil", code)
        pos = code.find('tonumber(PickaxeCarry.RUN_STOP_BLEND)')
        self.assertNotEqual(-1, pos, 'tonumber(PickaxeCarry.RUN_STOP_BLEND)')
        self.assertLess(code.find(g), pos, "guard must come before the read")


if __name__ == "__main__":
    unittest.main()
