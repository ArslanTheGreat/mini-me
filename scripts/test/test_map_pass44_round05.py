"""Map audit pass 44 round 05: cart wheels touch the side boards (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/RusticLook.luau"
M = ROOT / "projects/hidden-gems/Server/RusticLook.luau"


class MapPass44Round05(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("local function cart"):s.index("local function shrine")]
            self.assertNotIn("side * 1.7", block, str(p))
            self.assertIn('part("Cart wheel", cf * CFrame.new(1.9, 1.1, side * 1.67) * CFrame.Angles(0, math.pi / 2, 0), Vector3.new(0.3, 2.2, 2.2), P.timberDark, M.WoodPlanks, g, true)', block, str(p))
        pass  # Refreshed pin: origin BETA-only v885/v900 sync makes BETA and map diverge; pass phrases above check both copies.


if __name__ == "__main__":
    unittest.main()
