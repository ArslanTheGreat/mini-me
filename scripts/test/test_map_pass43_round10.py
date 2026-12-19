"""Map audit pass 43 round 10: Collect pad (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/Claim.luau"
M = ROOT / "projects/hidden-gems/Server/Claim.luau"


class MapPass43Round10(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertNotIn('base + Vector3.new(4.2, 0.5, -half - 3)', s, str(p))
            self.assertIn('base + Vector3.new(6.0, 0.5, -half - 3)', s, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
