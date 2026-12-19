"""Pass 37 round 2: OreNodes.letter refuses a non-number index before math.max.

New in pass 37: OreNodes had no earlier pass; OreNodes.letter passed a table or boolean index to math.max.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass36Round02Test(unittest.TestCase):
    def test_round_02_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/OreNodes.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function OreNodes.letter"):code.index("function OreNodes.folders")]
        guard = 'if type(index) ~= "number" and type(index) ~= "string" then'
        reset = "index = 1"
        read = "local n = tonumber(index)"
        self.assertIn(guard, fn)
        self.assertIn(reset, fn)
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(reset))
        self.assertLess(fn.index(reset), fn.index(read))

        self.assertIn("math.max(1, n)", fn)

if __name__ == "__main__":
    unittest.main()
