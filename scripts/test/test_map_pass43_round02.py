"""Map audit pass 43 round 02: Climb mark ring (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/GreatTreeRoute.luau"
M = ROOT / "projects/hidden-gems/Server/GreatTreeRoute.luau"


class MapPass43Round02(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertNotIn('Vector3.new(1.0, 1.0, 0.34), P.brass, M.Metal, false)', s, str(p))
            self.assertIn('CFrame.Angles(0, math.rad(-20), 0) * CFrame.Angles(0, math.pi / 2, 0),\n\t\tVector3.new(0.34, 1.0, 1.0), P.brass, M.Metal, false)', s, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
