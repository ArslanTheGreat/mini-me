"""Pass 27 round 6: PickaxeCarry.leanBlendFor refuses a non-table LEAN_BLEND_STAGE."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass27Round06Test(unittest.TestCase):
    def test_lean_blend_stage_table_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeCarry.leanBlendFor"):code.index("function PickaxeCarry.leanDepthFor")]
        guard = 'if type(PickaxeCarry.LEAN_BLEND_STAGE) ~= "table" then'
        reset = "PickaxeCarry.LEAN_BLEND_STAGE = {}"
        lookup = "local value = PickaxeCarry.LEAN_BLEND_STAGE[n]"
        for line in (guard, reset, lookup):
            self.assertIn(line, fn)
        self.assertLess(fn.index(guard), fn.index(reset))
        self.assertLess(fn.index(reset), fn.index(lookup))


if __name__ == "__main__":
    unittest.main()
