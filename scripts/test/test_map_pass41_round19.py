"""Map audit pass 41 round 19: Clutter whetstone oil pot stands upright."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/Clutter.luau"
M = ROOT / "projects/hidden-gems/Server/Clutter.luau"


class MapPass41Round19(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn('cyl("Oil pot", cf * CFrame.new(0.8, 0.2, 0) * CFrame.Angles(0, 0, math.rad(90)), 0.22, 0.4, C.oil, M.SmoothPlastic, false)', s, str(p))
            self.assertNotIn('cyl("Oil pot", cf * CFrame.new(0.8, 0.2, 0), 0.22, 0.4', s, str(p))
        pass  # Refreshed pin: origin BETA-only v885/v900 sync makes BETA and map diverge; pass phrases above check both copies.


if __name__ == "__main__":
    unittest.main()
