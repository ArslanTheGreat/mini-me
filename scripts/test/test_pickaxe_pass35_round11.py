"""Pass 35 round 11: PickaxeCarry.idleLift refuses a non-number IDLE_RATE before tonumber.

New in pass 35: pass 32 round 13 guarded the raw IDLE_BREATH read; IDLE_RATE in the same idleLift helper was still passed to tonumber directly.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass35Round11Test(unittest.TestCase):
    def test_round_11_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeCarry.idleLift"):code.index("local function smoothValue")]
        guard = 'if type(PickaxeCarry.IDLE_RATE) ~= "number" and type(PickaxeCarry.IDLE_RATE) ~= "string" then'
        reset = "PickaxeCarry.IDLE_RATE = nil"
        read = "local rate = tonumber(PickaxeCarry.IDLE_RATE) or 1.8"
        self.assertIn(guard, fn)
        self.assertIn(reset, fn)
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(reset))
        self.assertLess(fn.index(reset), fn.index(read))


if __name__ == "__main__":
    unittest.main()
