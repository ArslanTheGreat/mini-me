"""Pass 32 round 16: PickaxeCarry.feelPose refuses a non-number WALK_RATE before tonumber."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass32Round16Test(unittest.TestCase):
    def test_round_16_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function feelPose(st, clock, weight)"):code.index("local function carryBasis")]
        guard = 'if type(PickaxeCarry.WALK_RATE) ~= "number" and type(PickaxeCarry.WALK_RATE) ~= "string" then'
        self.assertIn(guard, fn)
        self.assertIn("PickaxeCarry.WALK_RATE = nil", fn)
        read = "local walkRate = tonumber(PickaxeCarry.WALK_RATE) or 9.5"
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
