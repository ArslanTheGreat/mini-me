"""Map audit pass 44 round 02: windlass drum fits between the posts (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/RusticLook.luau"
M = ROOT / "projects/hidden-gems/Server/RusticLook.luau"


class MapPass44Round02(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("local function windlass"):s.index("local function scaffold")]
            self.assertNotIn("Vector3.new(3.2, 1.1, 1.1)", block, str(p))
            self.assertIn('part("Windlass drum", cf * CFrame.new(0, 3.1, 0), Vector3.new(2.6, 1.1, 1.1), P.timberMid, M.WoodPlanks, g, true)', block, str(p))
        pass  # Refreshed pin: origin BETA-only v885/v900 sync makes BETA and map diverge; pass phrases above check both copies.


if __name__ == "__main__":
    unittest.main()
