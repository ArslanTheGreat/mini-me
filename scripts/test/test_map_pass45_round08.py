"""Map audit pass 45 round 08: rope bridge ended 0.74 stud short of deck(4141) west edge (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/GreatTreeRoute.luau"
M = ROOT / "projects/hidden-gems/Server/GreatTreeRoute.luau"


class MapPass45Round08(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertNotIn("bridge(4127, 22.8, zLine, 4138, 22.8, zLine, 2.6)", s, str(p))
            self.assertIn("bridge(4127, 22.8, zLine, 4138.5, 22.8, zLine, 2.6)", s, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
