"""Pass 37 round 4: OreNodes.dress refuses a non-number pick requirement before tonumber.

New in pass 37: OreNodes had no earlier pass; dress passed a table or boolean pickByGrade entry to tonumber.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass36Round04Test(unittest.TestCase):
    def test_round_04_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/OreNodes.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function OreNodes.dress"):code.index("function OreNodes.start")]
        guard = 'if type(need) ~= "number" and type(need) ~= "string" then'
        reset = "need = nil"
        read = "need = tonumber(need) or 1"
        self.assertIn(guard, fn)
        self.assertIn(reset, fn)
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(reset))
        self.assertLess(fn.index(reset), fn.index(read))


if __name__ == "__main__":
    unittest.main()
