"""Map audit pass 43 round 05: Finial cap (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/RusticFinish.luau"
M = ROOT / "projects/hidden-gems/Server/RusticFinish.luau"


class MapPass43Round05(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertNotIn('pos.Y + bands * radius * 0.3 + 1.5', s, str(p))
            self.assertIn('pos.Y + bands * radius * 0.3 + 1.45', s, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
