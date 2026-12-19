"""Pass 37 round 1: OreNodes.validCount refuses a non-number count before tonumber.

New in pass 37: OreNodes had no audit round in passes 1 to 35; validCount passed a table or boolean count straight to tonumber.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass36Round01Test(unittest.TestCase):
    def test_round_01_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/OreNodes.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function validCount"):code.index("function OreNodes.dress")]
        guard = 'if type(value) ~= "number" and type(value) ~= "string" then'
        reset = "value = nil"
        read = "local n = tonumber(value)"
        self.assertIn(guard, fn)
        self.assertIn(reset, fn)
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(reset))
        self.assertLess(fn.index(reset), fn.index(read))


if __name__ == "__main__":
    unittest.main()
