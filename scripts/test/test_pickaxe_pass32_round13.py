"""Pass 32 round 13: PickaxeCarry.idleLift refuses a non-number IDLE_BREATH before tonumber."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass32Round13Test(unittest.TestCase):
    def test_round_13_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeCarry.idleLift(clock: number): number"):code.index("local function smoothValue")]
        guard = 'if type(PickaxeCarry.IDLE_BREATH) ~= "number" and type(PickaxeCarry.IDLE_BREATH) ~= "string" then'
        self.assertIn(guard, fn)
        self.assertIn("PickaxeCarry.IDLE_BREATH = nil", fn)
        read = "local amp = tonumber(PickaxeCarry.IDLE_BREATH) or 0.012"
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
