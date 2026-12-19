"""Map audit pass 43 round 07: Root flare (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/RusticForms.luau"
M = ROOT / "projects/hidden-gems/Server/RusticForms.luau"


class MapPass43Round07(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertNotIn('CFrame.Angles(0, 0, math.rad(24))', s, str(p))
            self.assertIn('CFrame.Angles(0, 0, math.rad(-24))', s, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
