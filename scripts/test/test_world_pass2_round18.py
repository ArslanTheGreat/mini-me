"""World pass 2 round 18: HoleGrid scans must respect collision/water and slabs must be queryable."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "HoleGrid.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "HoleGrid.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class HoleGridFloorParamsTest(unittest.TestCase):
    def test_grid_rays_and_slab_queries_are_guarded(self) -> None:
        for path in (BETA, MAP):
            src = read(path)
            start = src.index("local function floorParams()")
            end = src.index("\nend", start) + 4
            block = src[start:end]
            self.assertIn("params.RespectCanCollide = true", block, path)
            self.assertIn("params.IgnoreWater = true", block, path)
            self.assertIn("local GRID_RAY = floorParams()", src, path)
            slab_start = src.index("local function slabAt(")
            slab_end = src.index("\nend", slab_start) + 4
            slab = src[slab_start:slab_end]
            self.assertIn("workspace:Raycast(at + Vector3.new(0, 4, 0), Vector3.new(0, -16, 0), GRID_RAY)", slab, path)
            self.assertIn("p.CanCollide = true", slab, path)
            self.assertIn("p.CanQuery = true", slab, path)
            self.assertIn("p.CanTouch = false", slab, path)
            self.assertNotIn("p.CanQuery = false", src, path)
            body = src[src.index("function HoleGrid.start("):]
            self.assertIn("workspace:Raycast(at + Vector3.new(0, 4, 0), Vector3.new(0, -16, 0), GRID_RAY)", body, path)

    def test_both_copies_keep_the_collision_params(self) -> None:
        for path in (BETA, MAP):
            src = read(path)
            self.assertGreaterEqual(src.count("GRID_RAY"), 3, path)


if __name__ == "__main__":
    unittest.main()
