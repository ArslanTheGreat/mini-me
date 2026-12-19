"""Map audit pass 43 round 19: Cart wheel broken (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/RusticLook.luau"
M = ROOT / "projects/hidden-gems/Server/RusticLook.luau"


class MapPass43Round19(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertNotIn('cf * CFrame.new(-2.0, 0.7, side * 2.0) * CFrame.Angles(math.pi / 2, 0, 0) * CFrame.Angles(0, 0, 0.2), Vector3.new(2.0, 0.28, 2.0)', s, str(p))
            self.assertIn('cf * CFrame.new(-2.0, 0.7, side * 2.0) * CFrame.Angles(0, math.pi / 2, 0) * CFrame.Angles(0, 0, 0.5) * CFrame.Angles(0, 0, 0.2), Vector3.new(0.28, 2.0, 2.0)', s, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
