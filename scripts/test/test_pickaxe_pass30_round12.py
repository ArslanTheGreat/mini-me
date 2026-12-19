"""Pass 30 round 12: PickaxeJuice.hitStreakAfterglow refuses non-number streak."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass30Round12Test(unittest.TestCase):
    def test_round_12_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeJuice.hitStreakAfterglow(streak): number"):code.index("function PickaxeJuice.hitStreakWarm(streak): number")]
        guard = 'if type(streak) ~= "number" and type(streak) ~= "string" then'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("local s = tonumber(streak)"))


if __name__ == "__main__":
    unittest.main()
