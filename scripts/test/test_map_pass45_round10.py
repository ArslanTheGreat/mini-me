"""Map audit pass 45 round 10: hollow trunk back wall blocked the lookout bridge doorway (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/GreatTreeRoute.luau"
M = ROOT / "projects/hidden-gems/Server/GreatTreeRoute.luau"


class MapPass45Round10(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertNotIn('part("Hollow trunk", CFrame.new(4160, 36, 776), Vector3.new(8.5, 12, 1.2), P.trunk, M.Wood, true)', s, str(p))
            self.assertIn('part("Hollow trunk", CFrame.new(4157.225, 36, 776), Vector3.new(2.95, 12, 1.2), P.trunk, M.Wood, true)', s, str(p))
            self.assertIn('part("Hollow trunk", CFrame.new(4162.775, 36, 776), Vector3.new(2.95, 12, 1.2), P.trunk, M.Wood, true)', s, str(p))
            self.assertIn('part("Hollow trunk", CFrame.new(4160, 40.8, 776), Vector3.new(2.6, 2.4, 1.2), P.trunk, M.Wood, false)', s, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
