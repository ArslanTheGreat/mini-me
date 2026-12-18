"""World pass 10 round 9: PhotoHelper head-room and sight rays ignore water.

Fresh fault: floorUnder set IgnoreWater, but the head-room and sight-line rays in shoot used a
separate RaycastParams with only RespectCanCollide, so a water part could read as blocked sight
or as the head-room object in a proof shot.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "PhotoHelper.luau"
M = ROOT / "projects" / "hidden-gems" / "Client" / "PhotoHelper.luau"


class T(unittest.TestCase):
    def test_shoot_rays_ignore_water(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            shoot = s[s.index("local function shoot("):s.index("_G.HG_CAM_RELEASE = releaseCamera")]
            self.assertIn("params.RespectCanCollide = true\n\tparams.IgnoreWater = true", shoot, str(p))
            self.assertLess(shoot.index("params.IgnoreWater = true"), shoot.index("workspace:Raycast(camPos"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
