"""Pass 24 round 17: Mining.rollTier and rollGrade fall back from a non-finite roll."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass24Round17Test(unittest.TestCase):
    def test_roll_helpers_sanitize_before_pick(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/Mining.luau").read_text(encoding="utf-8"))
        helper = code[code.index("local function safeRoll(roll: number): number"):code.index("function Mining.rollTier(roll: number): number")]
        read = "local r = tonumber(roll)"
        guard = "if not r or r ~= r or math.abs(r) == math.huge or r < 0 or r >= 1 then"
        for line in (read, guard, "return 0", "return r"):
            self.assertIn(line, helper)
        self.assertLess(helper.index(read), helper.index(guard))
        self.assertIn("return 0", helper[helper.index(guard):helper.index("return r")])
        tier = code[code.index("function Mining.rollTier(roll: number): number"):code.index("function Mining.rollGrade(roll: number): number")]
        grade = code[code.index("function Mining.rollGrade(roll: number): number"):code.index("function Mining.fragments(gradeName: string): number")]
        self.assertIn("return pick(Config.tierWeights, safeRoll(roll))", tier)
        self.assertIn("return pick(Config.gradeWeights, safeRoll(roll))", grade)
        self.assertNotIn("return pick(Config.tierWeights, roll)", code)
        self.assertNotIn("return pick(Config.gradeWeights, roll)", code)
        self.assertLess(code.index("local function safeRoll"), code.index("function Mining.rollTier"))


if __name__ == "__main__":
    unittest.main()
