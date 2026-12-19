"""Pass 35 round 6: PickaxeCarry.leanReturnFor refuses a non-number stage before tonumber.

New in pass 35: pass 27 round 8 guarded a non-table LEAN_RETURN; leanReturnFor's raw stage still reached tonumber directly.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass35Round06Test(unittest.TestCase):
    def test_round_06_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeCarry.leanReturnFor"):code.index("function PickaxeCarry.swingLiftFor")]
        guard = 'if type(stage) ~= "number" and type(stage) ~= "string" then'
        read = "local n = tonumber(stage) or 1"
        self.assertIn(guard, fn)
        self.assertIn("stage = 1", fn)
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
