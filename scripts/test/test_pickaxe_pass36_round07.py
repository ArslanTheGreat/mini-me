"""Pass 36 round 7: PickaxeCarry.feelPose air, lean and push config reads refuse non-number values"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass36Round07Test(unittest.TestCase):
    def test_round_07_carry_air_lean_push(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        g = 'if type(PickaxeCarry.AIR_TUCK) ~= "number" and type(PickaxeCarry.AIR_TUCK) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.AIR_TUCK = nil", code)
        for read in ("tonumber(PickaxeCarry.AIR_TUCK)",):
            pos = code.find(read)
            self.assertNotEqual(-1, pos, read)
            self.assertLess(code.find(g), pos, "AIR_TUCK guard must come before the read")
        g = 'if type(PickaxeCarry.AIR_HEAD) ~= "number" and type(PickaxeCarry.AIR_HEAD) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.AIR_HEAD = nil", code)
        for read in ("tonumber(PickaxeCarry.AIR_HEAD)",):
            pos = code.find(read)
            self.assertNotEqual(-1, pos, read)
            self.assertLess(code.find(g), pos, "AIR_HEAD guard must come before the read")
        g = 'if type(PickaxeCarry.AIR_WALK_CUT) ~= "number" and type(PickaxeCarry.AIR_WALK_CUT) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.AIR_WALK_CUT = nil", code)
        for read in ("tonumber(PickaxeCarry.AIR_WALK_CUT)",):
            pos = code.find(read)
            self.assertNotEqual(-1, pos, read)
            self.assertLess(code.find(g), pos, "AIR_WALK_CUT guard must come before the read")
        g = 'if type(PickaxeCarry.WALK_LEAN) ~= "number" and type(PickaxeCarry.WALK_LEAN) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.WALK_LEAN = nil", code)
        for read in ("tonumber(PickaxeCarry.WALK_LEAN)",):
            pos = code.find(read)
            self.assertNotEqual(-1, pos, read)
            self.assertLess(code.find(g), pos, "WALK_LEAN guard must come before the read")
        g = 'if type(PickaxeCarry.WALK_HEAD) ~= "number" and type(PickaxeCarry.WALK_HEAD) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.WALK_HEAD = nil", code)
        for read in ("tonumber(PickaxeCarry.WALK_HEAD)",):
            pos = code.find(read)
            self.assertNotEqual(-1, pos, read)
            self.assertLess(code.find(g), pos, "WALK_HEAD guard must come before the read")
        g = 'if type(PickaxeCarry.WALK_PUSH) ~= "number" and type(PickaxeCarry.WALK_PUSH) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.WALK_PUSH = nil", code)
        for read in ("tonumber(PickaxeCarry.WALK_PUSH)",):
            pos = code.find(read)
            self.assertNotEqual(-1, pos, read)
            self.assertLess(code.find(g), pos, "WALK_PUSH guard must come before the read")
        g = 'if type(PickaxeCarry.RUN_PUSH) ~= "number" and type(PickaxeCarry.RUN_PUSH) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.RUN_PUSH = nil", code)
        for read in ("tonumber(PickaxeCarry.RUN_PUSH)",):
            pos = code.find(read)
            self.assertNotEqual(-1, pos, read)
            self.assertLess(code.find(g), pos, "RUN_PUSH guard must come before the read")
        g = 'if type(PickaxeCarry.AIR_FALL) ~= "number" and type(PickaxeCarry.AIR_FALL) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.AIR_FALL = nil", code)
        for read in ("tonumber(PickaxeCarry.AIR_FALL)",):
            pos = code.find(read)
            self.assertNotEqual(-1, pos, read)
            self.assertLess(code.find(g), pos, "AIR_FALL guard must come before the read")


if __name__ == "__main__":
    unittest.main()
