"""Pass 37 round 15: PickaxeJuice.hitStreakBarHold refuses a non-number streak before tonumber.

New in pass 37: Pass 33 round 19 guarded hitStreakFlash raw streak type; hitStreakBarHold still passed the raw value to tonumber.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass36Round15Test(unittest.TestCase):
    def test_round_15_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeJuice.hitStreakBarHold"):code.index("function PickaxeJuice.hitStreakCore")]
        guard = 'if type(streak) ~= "number" and type(streak) ~= "string" then'
        reset = "streak = 0"
        read = "local s = tonumber(streak)"
        self.assertIn(guard, fn)
        self.assertIn(reset, fn)
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(reset))
        self.assertLess(fn.index(reset), fn.index(read))


if __name__ == "__main__":
    unittest.main()
