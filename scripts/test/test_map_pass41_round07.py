"""Map audit pass 41 round 7: RusticLook candle shrine stands on the ground."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/RusticLook.luau"
M = ROOT / "projects/hidden-gems/Server/RusticLook.luau"


class MapPass41Round7(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn('part("Shrine back", cf * CFrame.new(0, 1.4, -0.4), Vector3.new(2.6, 2.8, 0.3)', s, str(p))
            self.assertIn('part("Shrine shelf", cf * CFrame.new(0, 0.13, 0.3), Vector3.new(2.6, 0.26, 1.2)', s, str(p))
            self.assertIn('part("Candle", cf * CFrame.new(i * 0.7, 0.61, 0.3)', s, str(p))
            self.assertIn("CFrame.new(i * 0.7, 1.04, 0.3)", s, str(p))
            self.assertIn('part("Shrine cloth", cf * CFrame.new(0, 2.5, -0.18)', s, str(p))
            self.assertNotIn('part("Shrine back", cf * CFrame.new(0, 1.7, -0.4)', s, str(p))
        pass  # Refreshed pin: origin BETA-only v885/v900 sync makes BETA and map diverge; pass phrases above check both copies.


if __name__ == "__main__":
    unittest.main()
