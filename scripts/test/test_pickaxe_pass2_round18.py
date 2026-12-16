"""Pass 2 round 18: PickaxeLadder.gapFor derives its gap from the speed column."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LADDER = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "PickaxeLadder.luau"


class PickaxePass2Round18Test(unittest.TestCase):
    def test_gap_derived_from_speed_with_floor_and_ceiling(self) -> None:
        code = LADDER.read_text(encoding="utf-8")
        fn = code[code.index("function PickaxeLadder.gapFor(pick: number): number"):code.index("-- The clip length for every rung")]
        self.assertIn("PickaxeLadder.GAP_BASE / math.max(0.01, row.speed)", fn)
        self.assertIn("math.floor(raw * 1000 + 0.5) / 1000", fn)
        self.assertIn("math.max(PickaxeLadder.GAP_MIN, math.min(PickaxeLadder.GAP_BASE, gap))", fn)
        self.assertNotIn("row.gap", fn)
        # The rounded derivation matches each stored row gap exactly.
        import re
        rows = re.findall(r'speed = ([\d.]+), gap = ([\d.]+)', code)
        self.assertEqual(8, len(rows))
        for speed_s, gap_s in rows:
            raw = 0.900 / max(0.01, float(speed_s))
            gap = max(0.70, min(0.900, round(raw * 1000) / 1000))
            self.assertAlmostEqual(float(gap_s), gap, places=3)


if __name__ == "__main__":
    unittest.main()
