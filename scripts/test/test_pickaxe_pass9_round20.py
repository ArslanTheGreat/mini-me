"""Pass 9 round 20: pooled hit visuals skip destroyed chip and mote parts in late timers."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass9Round20Test(unittest.TestCase):
    def test_pooled_hit_timers_guard_parent(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function debris(seam: Model"):code.index("local function cracks(seam: Model")]
        self.assertEqual(2, fn.count("if slot.token == token and piece and piece.Parent then"))
        self.assertIn("if slot.token == token and mote and mote.Parent then", fn)
        self.assertLess(fn.index("if slot.token == token and piece and piece.Parent then"), fn.index("parkChip(piece)"))
        self.assertLess(fn.index("if slot.token == token and mote and mote.Parent then"), fn.index("mote.Transparency = 1"))


if __name__ == "__main__":
    unittest.main()
