"""Pass 48 round 05: Mining.gradeName refuses malformed gradeNames."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass48Round05Test(unittest.TestCase):
    def test_round_05(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/Mining.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function Mining.gradeName(grade: number): string"):code.index("function Mining.coreRoll(roll: number): boolean")]
        names = "local names = Config.gradeNames"
        guard = 'if type(names) ~= "table" or #names < 1 then'
        read = "local n = tonumber(grade)"
        self.assertIn(guard, fn)
        self.assertIn('return "I"', fn[fn.index(guard):fn.index(read)])
        self.assertLess(fn.index(names), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
