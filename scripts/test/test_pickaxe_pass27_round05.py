"""Pass 27 round 5: PickaxeCarry.swingLeanFor refuses a non-table STAGE_LEAN."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass27Round05Test(unittest.TestCase):
    def test_stage_lean_table_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeCarry.swingLeanFor"):code.index("function PickaxeCarry.leanBlendFor")]
        guard = 'if type(PickaxeCarry.STAGE_LEAN) ~= "table" then'
        reset = "PickaxeCarry.STAGE_LEAN = {}"
        lookup = "local value = PickaxeCarry.STAGE_LEAN[n]"
        for line in (guard, reset, lookup):
            self.assertIn(line, fn)
        self.assertLess(fn.index(guard), fn.index(reset))
        self.assertLess(fn.index(reset), fn.index(lookup))


if __name__ == "__main__":
    unittest.main()
