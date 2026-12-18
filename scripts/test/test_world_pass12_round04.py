"""World pass 12 round 4: PhotoHelper.clamp shot distance and height.

Fresh fault: shoot() accepted any finite distance and height, so a negative distance put the
camera behind the target and a huge height put it out of the map.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "PhotoHelper.luau"
M = ROOT / "projects" / "hidden-gems" / "Client" / "PhotoHelper.luau"


class T(unittest.TestCase):
    def test_shoot_clamps_distance_and_height(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            tail = s[s.index("local function shoot("):]
            block = tail[:tail.index("_G.HG_CAM_RELEASE = releaseCamera")]
            dist = "distance = math.clamp(finiteNumber(tonumber(distance), 20), 2, 200)"
            height = "height = math.clamp(finiteNumber(tonumber(height), 1.6), 0.5, 50)"
            self.assertIn(dist, block, str(p))
            self.assertIn(height, block, str(p))
            self.assertNotIn("distance = finiteNumber(tonumber(distance), 20)\n", block, str(p))
            self.assertNotIn("height = finiteNumber(tonumber(height), 1.6)\n", block, str(p))
            self.assertLess(block.index(dist), block.index("local tp = target.Position"), str(p))
            self.assertLess(block.index(height), block.index("local tp = target.Position"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
