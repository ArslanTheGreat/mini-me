"""World pass 8 round 11: AreaLight Light.check must exclude its own rig folder from its floor raycast."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "AreaLight.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "AreaLight.luau"


class T(unittest.TestCase):
    def test_check_raycast_uses_filtered_params(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("function Light.check()"):]
            for phrase in (
                "local params = RaycastParams.new()",
                "params.FilterType = Enum.RaycastFilterType.Exclude",
                "params.FilterDescendantsInstances = { folder }",
                "params.RespectCanCollide = true",
                "params.IgnoreWater = true",
                "workspace:Raycast(d.Position, Vector3.new(0, -120, 0), params)",
            ):
                self.assertIn(phrase, block, str(p))
            self.assertNotIn("workspace:Raycast(d.Position, Vector3.new(0, -120, 0))", block, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
