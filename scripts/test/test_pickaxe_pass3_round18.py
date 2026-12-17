"""Pass 3 round 18: server hit flash colour comes from PickaxeLadder glow."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass3Round18Test(unittest.TestCase):
    def test_hit_colour_reads_ladder_glow(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "PhysicalMining.luau").read_text(encoding="utf-8"))
        self.assertNotIn("TRAIL_COLOURS", code)
        self.assertIn("local function ladderTrailColour(index: number): Color3", code)
        fn = code[code.index("local function ladderTrailColour(index: number): Color3"):code.index("local TOOL = {}")]
        self.assertIn("local row = PickaxeLadder.rows[index]", fn)
        self.assertIn("local glow = row and row.glow", fn)
        self.assertIn("return Color3.fromRGB(glow[1], glow[2], glow[3])", fn)
        self.assertIn("trail = ladderTrailColour(i)", code)
        self.assertIn("local PickaxeLadder = require(", code)
        self.assertIn("trail = ladderTrailColour(i)", code)


if __name__ == "__main__":
    unittest.main()
