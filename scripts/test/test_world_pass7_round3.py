"""World pass 7 round 3: FloorPatch.hasGround must see collidable floors with CanQuery=false."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "FloorPatch.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "FloorPatch.luau"

class T(unittest.TestCase):
    def test_has_ground_falls_back_to_collision_overlap(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn("local overlapParams = OverlapParams.new()", s, str(p))
            self.assertIn("overlapParams.FilterType = Enum.RaycastFilterType.Exclude", s, str(p))
            self.assertIn("overlapParams.RespectCanCollide = true", s, str(p))
            self.assertIn("workspace:GetPartBoundsInBox(", s, str(p))
            block = s[s.index("local function hasGround("):s.index("local function patch(")]
            self.assertIn("if hit then return true end", block, str(p))
            self.assertIn("overlapParams.FilterDescendantsInstances = { ignore }", block, str(p))
            self.assertIn("hasGround(at, 12, folder)", s, str(p))
            self.assertIn("workspace:Raycast(at + Vector3.new(0, 8, 0), Vector3.new(0, -(8 + reach), 0), rayParams)", block, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))

if __name__ == "__main__":
    unittest.main()
