"""Map audit pass 42 round 11: route has no duplicate overlapping bridge at the hollow (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/GreatTreeRoute.luau"
M = ROOT / "projects/hidden-gems/Server/GreatTreeRoute.luau"


class MapPass42Round11(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            start = s[s.index("function Route.start()"):]
            self.assertNotIn("bridge(4160, 33.6, 781, 4160, 33.6, 774, 2.4)", start, str(p))
            self.assertIn("bridge(4160, 33.6, 782, 4160, 33.6, 770, 2.4)", start, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
