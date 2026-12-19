"""Map pass 20 round 20: CuttingHouse start ground rays can hit water or non-colliding parts."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src/server/CuttingHouse.luau"
MAP = ROOT / "projects/hidden-gems/Server/CuttingHouse.luau"
class MapPass20Round20(unittest.TestCase):
    def test_ground_rays_use_solid_floors(self) -> None:
        for path in (BETA, MAP):
            s = path.read_text(encoding="utf-8")
            start = s[s.index("function CuttingHouse.start()"):]
            self.assertIn("ray.IgnoreWater = true", start)
            self.assertIn("ray.RespectCanCollide = true", start)
            self.assertIn("drop.IgnoreWater = true", start)
            self.assertIn("drop.RespectCanCollide = true", start)
            self.assertLess(start.index("ray.RespectCanCollide = true"), start.index("workspace:Raycast"))
            self.assertLess(start.index("drop.RespectCanCollide = true"), start.index("workspace:Raycast(Vector3.new(cf.X"))
