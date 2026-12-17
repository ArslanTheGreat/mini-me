"""Pass 18 round 4: PickaxeLadder.row maps an infinite index to row 1, not the top row."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass18Round04Test(unittest.TestCase):
    def test_ladder_row_rejects_infinite_index(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeLadder.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeLadder.row(index: number)"):code.index("function PickaxeLadder.byKey(key: string)")]
        old = "if not n or not (n >= 1) then"
        guard = "if n == math.huge then"
        self.assertIn(old, fn)
        self.assertIn(guard, fn)
        self.assertLess(fn.index(old), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index("local i = math.clamp(math.floor(n), 1, #PickaxeLadder.rows)"))
        block = fn[fn.index(guard):]
        self.assertIn("n = 1", block[:block.index("local i = math.clamp")])


if __name__ == "__main__":
    unittest.main()
