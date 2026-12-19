"""World pass 10 round 5: HoleGrid excludes its own new slabs from the ground ray.

Fresh fault: GRID_RAY had no exclude filter. Once slabAt placed the first 12 x 12 slab its top sat
4 studs under the next grid ray, so hit.Distance < 10 skipped every neighbouring hole and the grid
left most of the surface route unfilled.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "HoleGrid.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "HoleGrid.luau"


class T(unittest.TestCase):
    def test_ground_ray_excludes_own_folder(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn("params.FilterType = Enum.RaycastFilterType.Exclude", s, str(p))
            slab = s[s.index("local function slabAt("):s.index("local started = false")]
            self.assertIn("GRID_RAY.FilterDescendantsInstances = { parent }", slab, str(p))
            self.assertLess(slab.index("GRID_RAY.FilterDescendantsInstances = { parent }"), slab.index("workspace:Raycast"), str(p))
            start = s[s.index("function HoleGrid.start("):]
            self.assertIn("GRID_RAY.FilterDescendantsInstances = { folder }", start, str(p))
            self.assertLess(start.index("GRID_RAY.FilterDescendantsInstances = { folder }"), start.index("for _, r in ipairs(REGIONS)"), str(p))
        # map copy keeps its map-key early return
        self.assertIn('mapKey.Value ~= "BETA"', M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
