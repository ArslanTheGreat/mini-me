"""Map audit pass 44 round 07: stair first step touches the street and top step reaches the deck (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/RusticLook.luau"
M = ROOT / "projects/hidden-gems/Server/RusticLook.luau"


class MapPass44Round07(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertNotIn("local cf = fromCf * CFrame.new(0, rise * i, run * i)", s, str(p))
            self.assertIn("local cf = fromCf * CFrame.new(0, rise * (i - 1) + 0.25, run * i)", s, str(p))
            self.assertIn("local stairRise = (deckY + 0.45 - streetY - 0.5) / 8", s, str(p))
            self.assertNotIn("stair(CFrame.new(3760, streetY + 1, 884), 8, 1.05, -2.1", s, str(p))
            self.assertIn('stair(CFrame.new(3760, streetY, 884), 9, stairRise, -2.1, folder("Stairs", root))', s, str(p))
        pass  # Refreshed pin: origin BETA-only v885/v900 sync makes BETA and map diverge; pass phrases above check both copies.


if __name__ == "__main__":
    unittest.main()
