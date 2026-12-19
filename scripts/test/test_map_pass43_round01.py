"""Map audit pass 43 round 01: Lookout lantern post (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/GreatTreeRoute.luau"
M = ROOT / "projects/hidden-gems/Server/GreatTreeRoute.luau"


class MapPass43Round01(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn('part("Lookout lantern post", CFrame.new(4157.2, 41.55, 759.4), Vector3.new(0.4, 2.3, 0.4), P.beam, M.Wood, true)', s, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
