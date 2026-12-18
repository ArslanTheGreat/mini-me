"""Pass 44 round 3: PickaxeLadder.order refuses a non-table rows table.

New in pass 44: order walked PickaxeLadder.rows with ipairs and read row.key with
no type guard.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass44Round03Test(unittest.TestCase):
    def test_round_03_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeLadder.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeLadder.order(): { string }"):code.index("function PickaxeLadder.row(index: number)")]
        rows = 'if type(PickaxeLadder.rows) ~= "table" then'
        loop = "for i, row in ipairs(PickaxeLadder.rows) do"
        entry = 'if type(row) == "table" and type(row.key) == "string" then'
        for line in (rows, loop, entry):
            self.assertIn(line, fn)
        self.assertLess(fn.index(rows), fn.index(loop))
        self.assertLess(fn.index(loop), fn.index(entry))


if __name__ == "__main__":
    unittest.main()
