"""Map audit pass 42 round 06: crownSpots rejects a deep buried trunk (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/RusticShapes.luau"
M = ROOT / "projects/hidden-gems/Server/RusticShapes.luau"


class MapPass42Round06(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn("if trunk and tip and ground and base >= ground - 1 and base - ground <= 2 then", s, str(p))
            self.assertNotIn("if trunk and tip and ground and base - ground <= 2 then", s, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
