"""Map audit pass 31 round 20: OreBreak.plain writes part properties on bad part or colour (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems" / "Server"

class MapPass31Round20(unittest.TestCase):
    def test_plain_guard(self) -> None:
        raw = (SRC / "Top/OreBreak.luau").read_text(encoding="utf-8")
        block = raw[raw.index('local function plain('):raw.index('local function thud(')]
        self.assertIn('if typeof(p) ~= "Instance" or not p:IsA("BasePart") or typeof(colour) ~= "Color3" then', block)
        self.assertLess(block.index('if typeof(p) ~= "Instance" or not p:IsA("BasePart") or typeof(colour) ~= "Color3" then'), block.index('p.Anchored = true'), block)
        self.assertIn('return p', block)
        self.assertLess(block.index('return p'), block.index('p.Anchored = true'), block)


if __name__ == "__main__":
    unittest.main()
