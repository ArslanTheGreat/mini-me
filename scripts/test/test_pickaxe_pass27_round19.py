"""Pass 27 round 19: PickaxeCarry.swingLiftFor(stage): number refuses a non-table STAGE_LIFT."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass27Round19Test(unittest.TestCase):
    def test_stage_lift_table_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeCarry.swingLiftFor(stage): number"):code.index("function PickaxeCarry.swingLiftBlendFor(stage): number")]
        guard = 'if type(PickaxeCarry.STAGE_LIFT) ~= "table" then'
        reset = "PickaxeCarry.STAGE_LIFT = {}"
        lookup = "local value = PickaxeCarry.STAGE_LIFT[n]"
        for line in (guard, reset, lookup):
            self.assertIn(line, fn)
        self.assertLess(fn.index(guard), fn.index(reset))
        self.assertLess(fn.index(reset), fn.index(lookup))


if __name__ == "__main__":
    unittest.main()
