"""Map audit pass 41 round 16: Clutter hand cart wheels stand upright on the axle at the sides."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/Clutter.luau"
M = ROOT / "projects/hidden-gems/Server/Clutter.luau"


class MapPass41Round16(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn('for _, oz in ipairs({ -1, 1 }) do', s, str(p))
            self.assertIn('cyl("Cart wheel", cf * CFrame.new(-0.55, 0.55, oz * 0.9) * CFrame.Angles(0, math.rad(90), 0), 0.55, 0.16, C.timberDark, M.Wood, true)', s, str(p))
            self.assertNotIn('cyl("Cart wheel", cf * CFrame.new(ox, 0.55, 0) * CFrame.Angles(0, 0, math.rad(90))', s, str(p))
        pass  # Refreshed pin: origin BETA-only v885/v900 sync makes BETA and map diverge; pass phrases above check both copies.


if __name__ == "__main__":
    unittest.main()
