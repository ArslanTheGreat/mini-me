"""Pass 44 round 5: PickaxeLadder.metaFor refuses a non-table OWNED_META.

New in pass 44: pass 25 round 3 guarded a non-string borrow; metaFor still
indexed a non-table OWNED_META table.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass44Round05Test(unittest.TestCase):
    def test_round_05_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeLadder.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeLadder.metaFor(borrow: string)"):code.index("function PickaxeLadder.speedFor")]
        guard = 'if type(PickaxeLadder.OWNED_META) ~= "table" then'
        use = "return PickaxeLadder.OWNED_META[borrow]"
        self.assertIn(guard, fn)
        self.assertIn(use, fn)
        self.assertLess(fn.index(guard), fn.index(use))


if __name__ == "__main__":
    unittest.main()
