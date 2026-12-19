"""Map audit pass 44 round 11: each leaning board sits on the ground at its own angle (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/Clutter.luau"
M = ROOT / "projects/hidden-gems/Server/Clutter.luau"


class MapPass44Round11(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("local function boards"):s.index("local function barrels")]
            self.assertNotIn("CFrame.new(i * 0.5 - 0.5, 1.4, 0)", block, str(p))
            self.assertIn("local y = 1.7 * math.cos(a) + 0.1 * math.sin(a)", block, str(p))
            self.assertIn("CFrame.new(i * 0.5 - 0.5, y, 0) * CFrame.Angles(0, 0, a)", block, str(p))
        pass  # Refreshed pin: origin BETA-only v885/v900 sync makes BETA and map diverge; pass phrases above check both copies.


if __name__ == "__main__":
    unittest.main()
