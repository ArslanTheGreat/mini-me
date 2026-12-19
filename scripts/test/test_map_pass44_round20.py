"""Map audit pass 44 round 20: lantern string posts stand on the street ground (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/RusticLook.luau"
M = ROOT / "projects/hidden-gems/Server/RusticLook.luau"


class MapPass44Round20(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("local function lanternString"):s.index("local function cart")]
            self.assertNotIn("CFrame.new(x1, y + 2.4, z), Vector3.new(0.4, 7.2, 0.4)", block, str(p))
            self.assertNotIn("CFrame.new(x2, y + 2.4, z), Vector3.new(0.4, 7.2, 0.4)", block, str(p))
            self.assertIn('part("String post", CFrame.new(x1, y + 1.0, z), Vector3.new(0.4, 10, 0.4), P.timberDark, M.WoodPlanks, g)', block, str(p))
            self.assertIn('part("String post", CFrame.new(x2, y + 1.0, z), Vector3.new(0.4, 10, 0.4), P.timberDark, M.WoodPlanks, g)', block, str(p))
        pass  # Refreshed pin: origin BETA-only v885/v900 sync makes BETA and map diverge; pass phrases above check both copies.


if __name__ == "__main__":
    unittest.main()
