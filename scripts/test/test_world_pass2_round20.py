"""World pass 2 round 20: FallSave ground memory rays must respect collision in BETA too."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "FallSave.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "FallSave.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class FallSaveGroundParamsTest(unittest.TestCase):
    def test_ray_and_overlap_params_respect_collision_and_ignore_water(self) -> None:
        for path in (BETA, MAP):
            src = read(path)
            start = src.index("local params = RaycastParams.new()")
            end = src.index("\n\n", start)
            block = src[start:end]
            self.assertIn("params.FilterType = Enum.RaycastFilterType.Exclude", block, path)
            self.assertIn("params.IgnoreWater = true", block, path)
            self.assertIn("params.RespectCanCollide = true", block, path)
            overlap = src[src.index("local overlapParams = OverlapParams.new()"):]
            self.assertIn("overlapParams.RespectCanCollide = true", overlap, path)
            self.assertIn("workspace:Raycast(root.Position, Vector3.new(0, -REACH, 0), params)", src, path)

    def test_beta_has_no_unfiltered_ground_ray(self) -> None:
        src = read(BETA)
        self.assertNotIn("params.RespectCanCollide = nil", src)
        self.assertIn("params.RespectCanCollide = true", src)


if __name__ == "__main__":
    unittest.main()
