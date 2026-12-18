"""Pass 44 round 1: PickaxeTiers.forPick refuses a non-table tier entry.

New in pass 44: pass 43 round 15 guarded a non-table tiers list; forPick still read
tier.pick on a non-table entry and returned a non-table best tier.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass44Round01Test(unittest.TestCase):
    def test_round_01_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeTiers.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeTiers.forPick(pick): any"):code.index("function PickaxeTiers.byKey(key): any")]
        loop = "for _, tier in ipairs(PickaxeTiers.tiers) do"
        guard = 'if type(tier) == "table" and type(tier.pick) == "number" and n >= tier.pick then'
        ret = "if type(best) ~= \"table\" then"
        self.assertIn(loop, fn)
        self.assertIn(guard, fn)
        self.assertIn(ret, fn)
        self.assertLess(fn.index(loop), fn.index(guard))
        self.assertLess(fn.index("end"), fn.index(ret))


if __name__ == "__main__":
    unittest.main()
