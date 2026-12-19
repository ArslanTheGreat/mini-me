"""World pass 12 round 19: HoleGrid.insideMine includes the mine boundary edges.

Fresh fault: insideMine used strict > and <, so grid columns exactly on x 4300 or z 884 were not
treated as mine and a slab could be placed on the mine boundary.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "HoleGrid.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "HoleGrid.luau"


class T(unittest.TestCase):
    def test_inside_mine_uses_inclusive_bounds_and_map_branch_kept(self):
        want = "return at.X >= 4300 and at.X <= 4420 and at.Z >= 884 and at.Z <= 1200"
        old = "return at.X > 4300 and at.X < 4420 and at.Z > 884 and at.Z < 1200"
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn(want, s, str(p))
            self.assertNotIn(old, s, str(p))
        beta = B.read_text(encoding="utf-8")
        mapping = M.read_text(encoding="utf-8")
        self.assertIn('mapKey.Value ~= "BETA"', mapping)
        self.assertIn('print("[Grid] map place " .. tostring(mapKey.Value) .. ": BETA hole grid skipped")', mapping)
        self.assertNotIn("HG_Beta_PlaceInfo", beta)


if __name__ == "__main__":
    unittest.main()
