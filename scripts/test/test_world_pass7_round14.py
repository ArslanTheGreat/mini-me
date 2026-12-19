"""World pass 7 round 14: FindGround must detect solid floors with CanQuery=false via overlap."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "FindGround.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "FindGround.luau"

class T(unittest.TestCase):
    def test_ground_checks_use_respect_collide_overlap(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn("local overlapParams = OverlapParams.new()", s, str(p))
            self.assertIn("overlapParams.RespectCanCollide = true", s, str(p))
            self.assertIn("workspace:GetPartBoundsInBox(", s, str(p))
            self.assertIn("local function solidGroundAt(", s, str(p))
            # World pass 12 round 5 (cd45ec1b) checks below the plinth and excludes the plinth itself.
            self.assertIn("solidGroundAt(plinth.Position, plinth.Position.Y - 0.4, 1.0, { folder, plinth })", s, str(p))
            self.assertIn("solidGroundAt(seam.Position, seam.Position.Y + 1, 6, { folder })", s, str(p))
            self.assertNotIn("workspace:Raycast(plinth.Position", s, str(p))
            self.assertNotIn("workspace:Raycast(seam.Position", s, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))

if __name__ == "__main__":
    unittest.main()
