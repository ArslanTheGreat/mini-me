"""Pass 52 round 01: PickaxeJuice module load refuses a non-table Ladder.rows."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass52Round01Test(unittest.TestCase):
    def test_round_01(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau").read_text(encoding="utf-8"))
        fn = code[code.index("PickaxeJuice.PROFILES = {}"):code.index("PickaxeJuice.ORDER =")]
        guard = 'if type(PickaxeLadder.rows) ~= "table" then'
        reset = "PickaxeLadder.rows = {}"
        loop = "for i, row in ipairs(PickaxeLadder.rows) do"
        for s in (guard, reset, loop, "PickaxeJuice.PROFILES[row.key] = {"):
            self.assertIn(s, fn)
        self.assertLess(fn.index(guard), fn.index(loop))
        self.assertIn(reset, fn[fn.index(guard):fn.index(loop)])


if __name__ == "__main__":
    unittest.main()
