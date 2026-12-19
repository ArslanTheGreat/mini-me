"""Pass 24 round 18: PickaxeCarry.returnRhythmFor refuses a non-table RHYTHM_RETURN."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass24Round18Test(unittest.TestCase):
    def test_return_rhythm_guards_rows_table(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeCarry.returnRhythmFor(stage): number"):code.index("function PickaxeCarry.returnHoldFor(stage): number")]
        read = "local n = tonumber(stage) or 1"
        guard = 'if type(PickaxeCarry.RHYTHM_RETURN) ~= "table" then'
        reset = "PickaxeCarry.RHYTHM_RETURN = {}"
        value = "local value = PickaxeCarry.RHYTHM_RETURN[n]"
        for line in (read, guard, reset, value):
            self.assertIn(line, fn)
        self.assertLess(fn.index(read), fn.index(guard))
        self.assertIn(reset, fn[fn.index(guard):fn.index(value)])
        self.assertLess(fn.index(guard), fn.index(value))


if __name__ == "__main__":
    unittest.main()
