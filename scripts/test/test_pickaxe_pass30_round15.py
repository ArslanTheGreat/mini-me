"""Pass 30 round 15: PickaxeJuice.hitHot channel refuses non-number values."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass30Round15Test(unittest.TestCase):
    def test_round_15_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeJuice.hitHot(stage): Color3"):code.index("function PickaxeJuice.hitStreakReach(streak, base): number")]
        guard = 'if type(v) ~= "number" and type(v) ~= "string" then'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("local n = tonumber(v)"))


if __name__ == "__main__":
    unittest.main()
