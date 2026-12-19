"""Map audit pass 41 round 4: RusticLook deck knee braces touch the deck underside and post."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/RusticLook.luau"
M = ROOT / "projects/hidden-gems/Server/RusticLook.luau"


class MapPass41Round4(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn("local braceHalf = 1.6 * math.cos(0.6)", s, str(p))
            self.assertIn("local braceRun = 1.6 * math.sin(0.6)", s, str(p))
            self.assertIn('part("Deck brace", CFrame.new(px - sx * braceRun, cf.Y - size.Y / 2 - braceHalf, pz)', s, str(p))
            self.assertNotIn("CFrame.new(px - sx * 1.6, cf.Y - 2.2, pz)", s, str(p))
        pass  # Refreshed pin: origin BETA-only v885/v900 sync makes BETA and map diverge; pass phrases above check both copies.


if __name__ == "__main__":
    unittest.main()
