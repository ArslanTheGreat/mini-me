"""Map audit pass 44 round 14: pulley wheel stands upright under the arm (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/Clutter.luau"
M = ROOT / "projects/hidden-gems/Server/Clutter.luau"


class MapPass44Round14(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("local function pulleyBasket"):s.index("local function shrine")]
            self.assertNotIn('cyl("Pulley wheel", cf * CFrame.new(0.6, 2.8, 0) * CFrame.Angles(0, 0, math.rad(90)), 0.25, 0.12', block, str(p))
            self.assertIn('cyl("Pulley wheel", cf * CFrame.new(0.6, 2.67, 0) * CFrame.Angles(0, math.rad(90), 0), 0.25, 0.12, C.timberDark, M.Wood, false)', block, str(p))
        pass  # Refreshed pin: origin BETA-only v885/v900 sync makes BETA and map diverge; pass phrases above check both copies.


if __name__ == "__main__":
    unittest.main()
