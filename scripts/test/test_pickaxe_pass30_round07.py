"""Pass 30 round 07: Mining.coreRoll refuses non-number roll."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass30Round07Test(unittest.TestCase):
    def test_round_07_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/Mining.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function Mining.coreRoll(roll: number): boolean"):code.index("function Mining.oddsOneIn(tier: number): number")]
        guard = 'if type(roll) ~= "number" and type(roll) ~= "string" then'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("local r = tonumber(roll)"))


if __name__ == "__main__":
    unittest.main()
