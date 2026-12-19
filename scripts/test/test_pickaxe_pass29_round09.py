"""Pass 29 round 9: PickaxeJuice.hitStreakReach refuses non-number streak or base."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass29Round09Test(unittest.TestCase):
    def test_round_09_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeJuice.hitStreakReach(streak, base): number"):code.index("function PickaxeJuice.hitStreakBar(streak, width)")]
        self.assertIn('if type(streak) ~= "number" and type(streak) ~= "string" then', fn)
        self.assertIn('if type(base) ~= "number" and type(base) ~= "string" then', fn)
        self.assertLess(fn.index('if type(streak) ~='), fn.index("local s = tonumber(streak)"))
        self.assertLess(fn.index('if type(base) ~='), fn.index("local b = tonumber(base)"))


if __name__ == "__main__":
    unittest.main()
