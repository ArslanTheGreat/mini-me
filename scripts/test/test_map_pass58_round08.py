"""Map audit pass 58 round 8: Cutting House bench detection uses the built house and finite root (TEST ONLY)."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ZS = ROOT / "projects/hidden-gems/src/client/ZoneSoundscape.luau"
WL = ROOT / "projects/hidden-gems/src/server/Wildlife.luau"


class MapPass58Round08(unittest.TestCase):
    def test_fix(self):
        s = ZS.read_text(encoding="utf-8")
        self.assertIn("local INDOOR_RADIUS = 12", s)
        bench = s[s.index("local function bench_position()"):s.index("local function inside_bench(point)")]
        self.assertIn('FindFirstChild("HG_CuttingHouse")', bench)
        self.assertIn('FindFirstChild("Cutting bench", true)', bench)
        self.assertIn("finite_position(bench)", bench)
        inside = s[s.index("local function inside_bench(point)"):s.index("local function near_cinder(point)")]
        self.assertIn("INDOOR_RADIUS * INDOOR_RADIUS", inside)


if __name__ == "__main__":
    unittest.main()
