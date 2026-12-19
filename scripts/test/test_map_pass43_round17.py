"""Map audit pass 43 round 17: Ladder rung (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/RusticLook.luau"
M = ROOT / "projects/hidden-gems/Server/RusticLook.luau"


class MapPass43Round17(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertNotIn('cf * CFrame.new(-2.9, i, 0.5) * CFrame.Angles(math.pi / 2, 0, 0), Vector3.new(0.14, 1, 0.14)', s, str(p))
            self.assertIn('cf * CFrame.new(-2.9, i, 0.5) * CFrame.Angles(0, math.pi / 2, 0), Vector3.new(1, 0.14, 0.14)', s, str(p))
        pass  # Refreshed pin: origin BETA-only v885/v900 sync makes BETA and map diverge; pass phrases above check both copies.


if __name__ == "__main__":
    unittest.main()
