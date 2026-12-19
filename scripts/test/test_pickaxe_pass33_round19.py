"""Pass 33 round 19: PickaxeJuice.hitStreakFlash refuses a non-number streak before tonumber.

New in pass 33: passes 29 to 32 guarded many streak helpers; hitStreakFlash, Heat and the later helpers still passed a table or boolean to tonumber."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass33Round19Test(unittest.TestCase):
    def test_round_19_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeJuice.hitStreakFlash(streak): number"):code.index("function PickaxeJuice.hitStreakHeat")]
        guard = 'if type(streak) ~= "number" and type(streak) ~= "string" then'
        read = "local s = tonumber(streak)"
        self.assertIn(guard, fn)
        self.assertIn("streak = 0", fn)
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
