"""Pass 37 round 5: OreNodes.dress refuses a non-table pickByGrade table.

New in pass 37: OreNodes had no earlier pass; dress indexed a non-table pickByGrade value with the grade number.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass36Round05Test(unittest.TestCase):
    def test_round_05_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/OreNodes.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function OreNodes.dress"):code.index("function OreNodes.start")]
        guard = 'local grades = Config.economy and Config.economy.pickByGrade'
        reset = 'if type(grades) == "table" then grades[number] else nil'
        read = 'local need = if type(grades) == "table" then grades[number] else nil'
        self.assertIn(guard, fn)
        self.assertIn(reset, fn)
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(read))

        self.assertNotIn("pickByGrade[number]", fn)

if __name__ == "__main__":
    unittest.main()
