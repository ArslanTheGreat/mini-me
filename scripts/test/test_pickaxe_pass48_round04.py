"""Pass 48 round 04: Mining.rollGrade refuses malformed gradeWeights."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass48Round04Test(unittest.TestCase):
    def test_round_04(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/Mining.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function Mining.rollGrade(roll: number): number"):code.index("function Mining.fragments(gradeName: string): number")]
        guard = 'if type(Config.gradeWeights) ~= "table" or #Config.gradeWeights < 1 then'
        read = "return pick(Config.gradeWeights, safeRoll(roll))"
        self.assertIn(guard, fn)
        self.assertIn("return 1", fn[fn.index(guard):fn.index(read)])
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
