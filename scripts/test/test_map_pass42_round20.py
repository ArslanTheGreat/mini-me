"""Map audit pass 42 round 20: winch drum lies on its axle and the handle meets it (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/Clutter.luau"
M = ROOT / "projects/hidden-gems/Server/Clutter.luau"


class MapPass42Round20(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("local function winch"):s.index("local function stoneGrades")]
            self.assertIn('cyl("Winch drum", cf * CFrame.new(0, 1.5, 0), 0.35, 1.4', block, str(p))
            self.assertNotIn('cyl("Winch drum", cf * CFrame.new(0, 1.5, 0) * CFrame.Angles(0, 0, math.rad(90))', block, str(p))
            self.assertIn('bx("Winch handle", cf * CFrame.new(0.75, 1.5, 0.3)', block, str(p))
        pass  # Refreshed pin: origin BETA-only v885/v900 sync makes BETA and map diverge; pass phrases above check both copies.


if __name__ == "__main__":
    unittest.main()
