"""Pass 31 round 05: PickaxeJuice.hitStreakSparkUp refuses a non-number streak."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass31Round05Test(unittest.TestCase):
    def test_round_05_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau").read_text(encoding="utf-8"))
        header = "function PickaxeJuice.hitStreakSparkUp(streak): number"
        start = code.index(header)
        fn = code[start:code.index("\nend", start)]
        guard = 'if type(streak) ~= "number" and type(streak) ~= "string" then'
        self.assertIn(guard, fn)
        self.assertIn("streak = 0", fn)
        read = "local s = tonumber(streak)"
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
