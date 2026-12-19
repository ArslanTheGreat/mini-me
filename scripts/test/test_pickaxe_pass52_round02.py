"""Pass 52 round 02: PickaxeJuice profile build skips a non-table ladder row."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass52Round02Test(unittest.TestCase):
    def test_round_02(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau").read_text(encoding="utf-8"))
        fn = code[code.index("PickaxeJuice.PROFILES = {}"):code.index("PickaxeJuice.ORDER =")]
        loop = "for i, row in ipairs(PickaxeLadder.rows) do"
        guard = 'if type(row) ~= "table" then'
        skip = "continue"
        use = "PickaxeJuice.PROFILES[row.key] = {"
        for s in (loop, guard, skip, use):
            self.assertIn(s, fn)
        self.assertLess(fn.index(loop), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(skip))
        self.assertLess(fn.index(skip), fn.index(use))


if __name__ == "__main__":
    unittest.main()
