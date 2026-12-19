"""Pass 27 round 20: PickaxeCarry.liftDepthFor(stage): number refuses a non-table LIFT_DEPTH_STAGE."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass27Round20Test(unittest.TestCase):
    def test_lift_depth_stage_table_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeCarry.liftDepthFor(stage): number"):code.index("function PickaxeCarry.liftReturnFor(stage): number")]
        guard = 'if type(PickaxeCarry.LIFT_DEPTH_STAGE) ~= "table" then'
        reset = "PickaxeCarry.LIFT_DEPTH_STAGE = {}"
        lookup = "local value = PickaxeCarry.LIFT_DEPTH_STAGE[n]"
        for line in (guard, reset, lookup):
            self.assertIn(line, fn)
        self.assertLess(fn.index(guard), fn.index(reset))
        self.assertLess(fn.index(reset), fn.index(lookup))


if __name__ == "__main__":
    unittest.main()
