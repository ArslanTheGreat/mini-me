"""Map audit pass 41 round 11: RusticForms rock slabs start at the sphere base, not its centre."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/RusticForms.luau"
M = ROOT / "projects/hidden-gems/Server/RusticForms.luau"


class MapPass41Round11(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn("local baseY = d.Position.Y - d.Size.Y / 2", s, str(p))
            self.assertIn("local base = CFrame.new(d.Position.X, baseY, d.Position.Z) * CFrame.Angles(0, math.rad(s % 360), 0)", s, str(p))
            self.assertIn("base * CFrame.new(((s + i) % 5) - 2, (i - 0.5) * 0.9, ((s + i * 3) % 5) - 2)", s, str(p))
            self.assertNotIn("i * 1.1 - 2", s, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
