"""Map audit pass 44 round 08: landing stair rises from the street to the landing (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/RusticLook.luau"
M = ROOT / "projects/hidden-gems/Server/RusticLook.luau"


class MapPass44Round08(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertNotIn("stair(CFrame.new(3760, streetY + 1, 953), 8, 1.05, 2.1", s, str(p))
            self.assertIn('stair(CFrame.new(3760, streetY, 971.8), 9, stairRise, -2.1, folder("Stairs", root))', s, str(p))
        pass  # Refreshed pin: origin BETA-only v885/v900 sync makes BETA and map diverge; pass phrases above check both copies.


if __name__ == "__main__":
    unittest.main()
