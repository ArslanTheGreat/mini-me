"""Map audit pass 42 round 12: route supports collide like posts (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/GreatTreeRoute.luau"
M = ROOT / "projects/hidden-gems/Server/GreatTreeRoute.luau"


class MapPass42Round12(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            start = s[s.index("function Route.start()"):]
            self.assertIn('Vector3.new(0.7, h, 0.7), P.beam, M.Wood, true)', start, str(p))
            self.assertNotIn('Vector3.new(0.7, h, 0.7), P.beam, M.Wood, false)', start, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
