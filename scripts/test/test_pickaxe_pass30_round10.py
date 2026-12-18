"""Pass 30 round 10: PickaxeJuice.hitStreakBar refuses non-number streak and width."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass30Round10Test(unittest.TestCase):
    def test_round_10_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeJuice.hitStreakBar(streak, width): number"):code.index("function PickaxeJuice.hitStreakPitch(streak): number")]
        sguard = 'if type(streak) ~= "number" and type(streak) ~= "string" then'
        wguard = 'if type(width) ~= "number" and type(width) ~= "string" then'
        self.assertIn(sguard, fn)
        self.assertIn(wguard, fn)
        self.assertLess(fn.index(sguard), fn.index("local s = tonumber(streak)"))
        self.assertLess(fn.index(wguard), fn.index("local w = tonumber(width)"))


if __name__ == "__main__":
    unittest.main()
