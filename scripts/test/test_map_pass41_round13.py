"""Map audit pass 41 round 13: RusticFinish deck roof slabs slope down from the ridge."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/RusticFinish.luau"
M = ROOT / "projects/hidden-gems/Server/RusticFinish.luau"


class MapPass41Round13(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn("* CFrame.Angles(0, 0, math.rad(-sx * 16))", s, str(p))
            self.assertNotIn("* CFrame.Angles(0, 0, math.rad(sx * 16))", s, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
