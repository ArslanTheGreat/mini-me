"""Map audit pass 44 round 10: crate band shares the crate yaw (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/Clutter.luau"
M = ROOT / "projects/hidden-gems/Server/Clutter.luau"


class MapPass44Round10(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("local function crates"):s.index("local function boards")]
            self.assertNotIn('bx("Clutter band", cf * off * CFrame.new(0, 0.4, 0)', block, str(p))
            self.assertIn("local yaw = CFrame.Angles(0, math.rad(((s + i * 17) % 24) - 12), 0)", block, str(p))
            self.assertIn('bx("Clutter band", cf * off * yaw * CFrame.new(0, 0.4, 0)', block, str(p))
        pass  # Refreshed pin: origin BETA-only v885/v900 sync makes BETA and map diverge; pass phrases above check both copies.


if __name__ == "__main__":
    unittest.main()
