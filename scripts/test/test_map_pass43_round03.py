"""Map audit pass 43 round 03: trunk hollow (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/shared/TreeRoute.luau"
M = ROOT / "projects/hidden-gems/Shared/TreeRoute.luau"


class MapPass43Round03(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertNotIn('pos = Vector3.new(4160, 33.8, 776)', s, str(p))
            self.assertIn('pos = Vector3.new(4160, 33.6, 779)', s, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
