"""Pass 35 round 9: PickaxeCarry.liftDepthFor refuses a non-number stage before tonumber.

New in pass 35: pass 27 round 20 guarded a non-table LIFT_DEPTH_STAGE; liftDepthFor's raw stage still reached tonumber directly.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass35Round09Test(unittest.TestCase):
    def test_round_09_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeCarry.liftDepthFor"):code.index("function PickaxeCarry.liftReturnFor")]
        guard = 'if type(stage) ~= "number" and type(stage) ~= "string" then'
        read = "local n = tonumber(stage) or 1"
        self.assertIn(guard, fn)
        self.assertIn("stage = 1", fn)
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
