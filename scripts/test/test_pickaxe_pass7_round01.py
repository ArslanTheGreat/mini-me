"""Pass 7 round 1: PickaxeLadder.row sanitizes a NaN index."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass7Round01Test(unittest.TestCase):
    def test_ladder_row_sanitizes_nan(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "PickaxeLadder.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeLadder.row(index: number)"):code.index("function PickaxeLadder.byKey(key: string)")]
        self.assertIn("local n = tonumber(index)", fn)
        self.assertIn("if not n or not (n >= 1) then", fn)
        self.assertIn("n = 1", fn)
        self.assertLess(fn.index("if not n or not (n >= 1) then"), fn.index("math.clamp(math.floor(n), 1, #PickaxeLadder.rows)"))


if __name__ == "__main__":
    unittest.main()
