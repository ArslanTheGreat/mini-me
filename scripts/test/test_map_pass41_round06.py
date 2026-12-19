"""Map audit pass 41 round 6: RusticLook wall moss follows the wall face, including Z-long walls."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/RusticLook.luau"
M = ROOT / "projects/hidden-gems/Server/RusticLook.luau"


class MapPass41Round6(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn("local function mossPatch(x, y, z, sx, sz, parent, yaw)", s, str(p))
            self.assertIn('local turn = if type(yaw) == "number" and yaw == yaw and math.abs(yaw) ~= math.huge then yaw else 0', s, str(p))
            self.assertIn('part("Moss patch", CFrame.new(x, y, z) * CFrame.Angles(0, turn + math.random(-1, 1) * 0.2, 0)', s, str(p))
            self.assertIn("if d.Size.X >= d.Size.Z then", s, str(p))
            self.assertIn("local face = d.Position + Vector3.new(0, -d.Size.Y / 2 + 1.2, d.Size.Z / 2 + 0.12)", s, str(p))
            self.assertIn("local face = d.Position + Vector3.new(d.Size.X / 2 + 0.12, -d.Size.Y / 2 + 1.2, d.Position.Z)", s, str(p))
            self.assertIn("mossPatch(face.X, face.Y, d.Position.Z, d.Size.Z * 0.8, 0.9, moss, math.pi / 2)", s, str(p))
        pass  # Refreshed pin: origin BETA-only v885/v900 sync makes BETA and map diverge; pass phrases above check both copies.


if __name__ == "__main__":
    unittest.main()
