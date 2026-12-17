"""World pass 4 round 9: BETA UndergroundLight must respect freshAreas backoff nil."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "UndergroundLight.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "UndergroundLight.luau"


class UndergroundLightAreaBackoffTest(unittest.TestCase):
    def test_beta_guards_areas_now_before_pick(self) -> None:
        src = BETA.read_text(encoding="utf-8")
        self.assertTrue("local here = CaveLight.pick(position, freshAreas())" not in src, "beta raw pick remains")
        self.assertTrue("local areasNow = freshAreas()" in src, "beta must keep areasNow")
        self.assertTrue("if not areasNow then" in src, "beta needs backoff early return")
        start = src.index("local areasNow = freshAreas()")
        block = src[start:]
        self.assertLess(block.index("if not areasNow then"), block.index("local here = CaveLight.pick(position, areasNow)"), "guard must precede pick")
        self.assertTrue("return" in block[block.index("if not areasNow then"):block.index("local here = CaveLight.pick(position, areasNow)")], "backoff must return early")

    def test_map_keeps_same_backoff_guard(self) -> None:
        src = MAP.read_text(encoding="utf-8")
        self.assertTrue("local areasNow = freshAreas()" in src, "map areasNow stays")
        self.assertTrue("if not areasNow then" in src, "map backoff guard stays")
        self.assertTrue("local here = CaveLight.pick(position, areasNow)" in src, "map pick uses areasNow")
        self.assertTrue("local here = CaveLight.pick(position, freshAreas())" not in src, "map raw pick gone")


if __name__ == "__main__":
    unittest.main()
