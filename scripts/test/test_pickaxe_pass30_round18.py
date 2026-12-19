"""Pass 30 round 18: PickaxeCarry.returnHoldFor refuses non-number stage."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass30Round18Test(unittest.TestCase):
    def test_round_18_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeCarry.returnHoldFor(stage): number"):code.index("function PickaxeCarry.releaseUrgencyFor(stage): number")]
        guard = 'if type(stage) ~= "number" and type(stage) ~= "string" then'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("local n = tonumber(stage) or 1"))


if __name__ == "__main__":
    unittest.main()
