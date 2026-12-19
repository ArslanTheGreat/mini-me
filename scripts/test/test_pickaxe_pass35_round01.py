"""Pass 35 round 1: PickaxeCarry.dropReturnFor refuses a non-number stage before tonumber.

New in pass 35: pass 27 round 4 guarded a non-table DROP_RETURN_STAGE and pass 33 round 17 guarded dropDepthFor's raw stage; dropReturnFor's own raw stage still reached tonumber directly.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass35Round01Test(unittest.TestCase):
    def test_round_01_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeCarry.dropReturnFor"):code.index("function PickaxeCarry.swingDropFor")]
        guard = 'if type(stage) ~= "number" and type(stage) ~= "string" then'
        read = "local n = tonumber(stage) or 1"
        self.assertIn(guard, fn)
        self.assertIn("stage = 1", fn)
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
