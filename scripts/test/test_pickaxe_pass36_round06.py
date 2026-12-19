"""Pass 36 round 6: PickaxeCarry.feelPose idle, walk and sprint config reads refuse non-number values"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass36Round06Test(unittest.TestCase):
    def test_round_06_carry_walk_sprint(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        g = 'if type(PickaxeCarry.IDLE_MOVE_CUT) ~= "number" and type(PickaxeCarry.IDLE_MOVE_CUT) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.IDLE_MOVE_CUT = nil", code)
        for read in ("tonumber(PickaxeCarry.IDLE_MOVE_CUT)",):
            pos = code.find(read)
            self.assertNotEqual(-1, pos, read)
            self.assertLess(code.find(g), pos, "IDLE_MOVE_CUT guard must come before the read")
        g = 'if type(PickaxeCarry.WALK_RATE_SPEED) ~= "number" and type(PickaxeCarry.WALK_RATE_SPEED) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.WALK_RATE_SPEED = nil", code)
        for read in ("tonumber(PickaxeCarry.WALK_RATE_SPEED)",):
            pos = code.find(read)
            self.assertNotEqual(-1, pos, read)
            self.assertLess(code.find(g), pos, "WALK_RATE_SPEED guard must come before the read")
        g = 'if type(PickaxeCarry.WALK_BOB) ~= "number" and type(PickaxeCarry.WALK_BOB) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.WALK_BOB = nil", code)
        for read in ("tonumber(PickaxeCarry.WALK_BOB)",):
            pos = code.find(read)
            self.assertNotEqual(-1, pos, read)
            self.assertLess(code.find(g), pos, "WALK_BOB guard must come before the read")
        g = 'if type(PickaxeCarry.WALK_SWAY) ~= "number" and type(PickaxeCarry.WALK_SWAY) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.WALK_SWAY = nil", code)
        for read in ("tonumber(PickaxeCarry.WALK_SWAY)",):
            pos = code.find(read)
            self.assertNotEqual(-1, pos, read)
            self.assertLess(code.find(g), pos, "WALK_SWAY guard must come before the read")
        g = 'if type(PickaxeCarry.SPRINT_RATE) ~= "number" and type(PickaxeCarry.SPRINT_RATE) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.SPRINT_RATE = nil", code)
        for read in ("tonumber(PickaxeCarry.SPRINT_RATE)",):
            pos = code.find(read)
            self.assertNotEqual(-1, pos, read)
            self.assertLess(code.find(g), pos, "SPRINT_RATE guard must come before the read")
        g = 'if type(PickaxeCarry.SPRINT_RATE_SPEED) ~= "number" and type(PickaxeCarry.SPRINT_RATE_SPEED) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.SPRINT_RATE_SPEED = nil", code)
        for read in ("tonumber(PickaxeCarry.SPRINT_RATE_SPEED)",):
            pos = code.find(read)
            self.assertNotEqual(-1, pos, read)
            self.assertLess(code.find(g), pos, "SPRINT_RATE_SPEED guard must come before the read")
        g = 'if type(PickaxeCarry.SPRINT_BOB) ~= "number" and type(PickaxeCarry.SPRINT_BOB) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.SPRINT_BOB = nil", code)
        for read in ("tonumber(PickaxeCarry.SPRINT_BOB)",):
            pos = code.find(read)
            self.assertNotEqual(-1, pos, read)
            self.assertLess(code.find(g), pos, "SPRINT_BOB guard must come before the read")
        g = 'if type(PickaxeCarry.SPRINT_LEAN) ~= "number" and type(PickaxeCarry.SPRINT_LEAN) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.SPRINT_LEAN = nil", code)
        for read in ("tonumber(PickaxeCarry.SPRINT_LEAN)",):
            pos = code.find(read)
            self.assertNotEqual(-1, pos, read)
            self.assertLess(code.find(g), pos, "SPRINT_LEAN guard must come before the read")
        g = 'if type(PickaxeCarry.SPRINT_HEAD) ~= "number" and type(PickaxeCarry.SPRINT_HEAD) ~= "string" then'
        self.assertIn(g, code)
        self.assertIn("PickaxeCarry.SPRINT_HEAD = nil", code)
        for read in ("tonumber(PickaxeCarry.SPRINT_HEAD)",):
            pos = code.find(read)
            self.assertNotEqual(-1, pos, read)
            self.assertLess(code.find(g), pos, "SPRINT_HEAD guard must come before the read")


if __name__ == "__main__":
    unittest.main()
