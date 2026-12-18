"""Pass 48 round 03: Mining.rollTier refuses malformed tierWeights."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass48Round03Test(unittest.TestCase):
    def test_round_03(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/Mining.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function Mining.rollTier(roll: number): number"):code.index("function Mining.rollGrade(roll: number): number")]
        guard = 'if type(Config.tierWeights) ~= "table" or #Config.tierWeights < 1 then'
        read = "return pick(Config.tierWeights, safeRoll(roll))"
        self.assertIn(guard, fn)
        self.assertIn("return 1", fn[fn.index(guard):fn.index(read)])
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
