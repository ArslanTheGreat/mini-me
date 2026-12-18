"""Pass 30 round 09: Mining.gradeName refuses non-number grade."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass30Round09Test(unittest.TestCase):
    def test_round_09_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/Mining.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function Mining.gradeName(grade: number): string"):code.index("function Mining.coreRoll(roll: number): boolean")]
        guard = 'if type(grade) ~= "number" and type(grade) ~= "string" then'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("local n = tonumber(grade)"))


if __name__ == "__main__":
    unittest.main()
