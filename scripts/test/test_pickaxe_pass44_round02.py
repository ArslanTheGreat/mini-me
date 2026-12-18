"""Pass 44 round 2: PickaxeTiers.byKey refuses a non-table tier entry.

New in pass 44: pass 43 round 14 guarded a non-table tiers list; byKey still read
tier.key on a non-table entry.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass44Round02Test(unittest.TestCase):
    def test_round_02_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeTiers.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeTiers.byKey(key): any"):code.index("PickaxeTiers.structures")]
        loop = "for _, tier in ipairs(PickaxeTiers.tiers) do"
        guard = 'if type(tier) == "table" and tier.key == key then'
        self.assertIn(loop, fn)
        self.assertIn(guard, fn)
        self.assertLess(fn.index(loop), fn.index(guard))


if __name__ == "__main__":
    unittest.main()
