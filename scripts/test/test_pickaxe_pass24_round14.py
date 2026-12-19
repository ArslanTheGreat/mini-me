"""Pass 24 round 14: Mining.gradeName falls back on a non-finite grade."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass24Round14Test(unittest.TestCase):
    def test_grade_name_guards_grade(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/Mining.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function Mining.gradeName(grade: number): string"):code.index("function Mining.coreRoll(roll: number): boolean")]
        names = "local names = Config.gradeNames"
        read = "local n = tonumber(grade)"
        guard = "if not n or n ~= n or math.abs(n) == math.huge then"
        ret = "return names[math.clamp(math.floor(n), 1, #names)]"
        for line in (names, read, guard, "n = 1", ret):
            self.assertIn(line, fn)
        self.assertLess(fn.index(names), fn.index(read))
        self.assertLess(fn.index(read), fn.index(guard))
        self.assertIn("n = 1", fn[fn.index(guard):fn.index(ret)])
        self.assertLess(fn.index(guard), fn.index(ret))
        self.assertNotIn("math.clamp(math.floor(grade)", fn)


if __name__ == "__main__":
    unittest.main()
