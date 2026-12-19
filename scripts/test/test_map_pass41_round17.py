"""Map audit pass 41 round 17: Clutter bucket stands upright with its handle on the rim."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/Clutter.luau"
M = ROOT / "projects/hidden-gems/Server/Clutter.luau"


class MapPass41Round17(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn('cyl("Bucket", cf * CFrame.new(0, 0.35, 0) * CFrame.Angles(0, 0, math.rad(90)), 0.4, 0.7, C.timber, M.WoodPlanks, false)', s, str(p))
            self.assertIn('bx("Bucket handle", cf * CFrame.new(0, 0.71, 0), Vector3.new(0.7, 0.06, 0.06)', s, str(p))
            self.assertNotIn('cyl("Bucket", cf * CFrame.new(0, 0.4, 0), 0.4, 0.7', s, str(p))
        pass  # Refreshed pin: origin BETA-only v885/v900 sync makes BETA and map diverge; pass phrases above check both copies.


if __name__ == "__main__":
    unittest.main()
