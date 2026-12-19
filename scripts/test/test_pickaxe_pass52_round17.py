"""Pass 52 round 17: PickaxeLadder.row refuses a non-table row entry."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass52Round17Test(unittest.TestCase):
    def test_round_17(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeLadder.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeLadder.row(index: number)"):code.index("function PickaxeLadder.byKey")]
        pick = "local i = math.clamp(math.floor(n), 1, #PickaxeLadder.rows)"
        row = "local row = PickaxeLadder.rows[i]"
        guard = 'if type(row) ~= "table" then'
        nil = "return nil, i"
        ret = "return row, i"
        for s in (pick, row, guard, nil, ret):
            self.assertIn(s, fn)
        self.assertLess(fn.index(pick), fn.index(row))
        self.assertLess(fn.index(row), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(nil))
        self.assertLess(fn.index(nil), fn.index(ret))


if __name__ == "__main__":
    unittest.main()
