"""Map audit pass 45 round 12: landing step top sat 0.4 above the stair top (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/GreatTreeRoute.luau"
M = ROOT / "projects/hidden-gems/Server/GreatTreeRoute.luau"


class MapPass45Round12(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertNotIn('part("Route landing step", CFrame.new(4104, baseY + 0.2, zLine)', s, str(p))
            self.assertIn('part("Route landing step", CFrame.new(4104, baseY - 0.2, zLine)', s, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
