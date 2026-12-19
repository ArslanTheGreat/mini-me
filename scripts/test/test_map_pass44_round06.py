"""Map audit pass 44 round 06: broken cart wheels stay sunk but above the ground (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/RusticLook.luau"
M = ROOT / "projects/hidden-gems/Server/RusticLook.luau"


class MapPass44Round06(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("local function cart"):s.index("local function shrine")]
            self.assertNotIn("CFrame.new(-2.0, 0.7, side * 2.0)", block, str(p))
            self.assertIn('part("Cart wheel broken", cf * CFrame.new(-2.0, 1.2, side * 2.0) * CFrame.Angles(0, math.pi / 2, 0) * CFrame.Angles(0, 0, 0.5) * CFrame.Angles(0, 0, 0.2), Vector3.new(0.28, 2.0, 2.0), P.timberDark, M.WoodPlanks, g, true)', block, str(p))
        pass  # Refreshed pin: origin BETA-only v885/v900 sync makes BETA and map diverge; pass phrases above check both copies.


if __name__ == "__main__":
    unittest.main()
