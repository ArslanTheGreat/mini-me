"""Map audit pass 41 round 9: RusticForms water kerbs run along the long edge of Z-long water."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/RusticForms.luau"
M = ROOT / "projects/hidden-gems/Server/RusticForms.luau"


class MapPass41Round9(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn("and (d.Size.X > 8 or d.Size.Z > 8) then", s, str(p))
            self.assertIn("if d.Size.X >= d.Size.Z then", s, str(p))
            self.assertIn('part("Water kerb", d.CFrame * CFrame.new(d.Size.X / 2, d.Size.Y / 2 + 0.3, 0) * CFrame.Angles(0, math.pi / 2, 0),', s, str(p))
            self.assertIn("Vector3.new(d.Size.Z, 0.9, 1.2), P.stoneWarm, M.Slate, detail)", s, str(p))
            self.assertNotIn('and d.Size.X > 8 then', s, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
