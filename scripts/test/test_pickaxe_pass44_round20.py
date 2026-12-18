"""Pass 44 round 20: PickaxeLadder.row refuses a non-table or empty rows table.

New in pass 44: row passed PickaxeLadder.rows to # and indexed it even when rows
was not a table or was empty.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass44Round20Test(unittest.TestCase):
    def test_round_20_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeLadder.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeLadder.row(index: number)"):code.index("function PickaxeLadder.byKey(key: string)")]
        guard = 'if type(PickaxeLadder.rows) ~= "table" or #PickaxeLadder.rows < 1 then'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("if type(index) ~= \"number\" and type(index) ~= \"string\" then"))


if __name__ == "__main__":
    unittest.main()
