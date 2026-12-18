"""Pass 27 round 1: PickaxeCarry.returnBlendFor refuses a non-table RETURN_BLEND_STAGE."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass27Round01Test(unittest.TestCase):
    def test_return_blend_stage_table_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeCarry.returnBlendFor"):code.index("function PickaxeCarry.dropBlendFor")]
        guard = 'if type(PickaxeCarry.RETURN_BLEND_STAGE) ~= "table" then'
        reset = "PickaxeCarry.RETURN_BLEND_STAGE = {}"
        lookup = "local value = PickaxeCarry.RETURN_BLEND_STAGE[n]"
        for line in (guard, reset, lookup):
            self.assertIn(line, fn)
        self.assertLess(fn.index(guard), fn.index(reset))
        self.assertLess(fn.index(reset), fn.index(lookup))


if __name__ == "__main__":
    unittest.main()
