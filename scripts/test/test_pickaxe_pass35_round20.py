"""Pass 35 round 20: PickaxeSwing PreSimulation refuses a non-number dt before tonumber.

New in pass 35: pass 8 round 5 guarded a NaN, negative or infinite dt after tonumber; the raw table or boolean dt argument was still passed to tonumber directly.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass35Round20Test(unittest.TestCase):
    def test_round_20_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeSwing.luau").read_text(encoding="utf-8"))
        loop = code[code.index("RunService.PreSimulation:Connect(function(dt)"):code.index("function PickaxeSwing.stop(character)")]
        guard = 'if type(dt) ~= "number" and type(dt) ~= "string" then'
        reset = "dt = 0"
        read = "local step = tonumber(dt)"
        self.assertIn(guard, loop)
        self.assertIn(reset, loop)
        self.assertIn(read, loop)
        self.assertLess(loop.index(guard), loop.index(reset))
        self.assertLess(loop.index(reset), loop.index(read))


if __name__ == "__main__":
    unittest.main()
