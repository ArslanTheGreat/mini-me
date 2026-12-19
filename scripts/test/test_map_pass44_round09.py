"""Map audit pass 44 round 09: crate grid has no duplicate overlap and stacked rows touch (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/Clutter.luau"
M = ROOT / "projects/hidden-gems/Server/Clutter.luau"


class MapPass44Round09(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertNotIn("math.floor((i - 1) / 2) * 1.4, (i % 3) * 0.4 - 0.4", s, str(p))
            self.assertIn("local off = CFrame.new(((i - 1) % 2) * 1.5 - 0.7, math.floor((i - 1) / 2) * 1.3, ((i - 1) % 2) * 0.3 - 0.15)", s, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
