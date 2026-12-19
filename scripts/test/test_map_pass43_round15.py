"""Map audit pass 43 round 15: Windlass drum (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/RusticLook.luau"
M = ROOT / "projects/hidden-gems/Server/RusticLook.luau"


class MapPass43Round15(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertNotIn('cf * CFrame.new(0, 3.1, 0) * CFrame.Angles(0, 0, math.pi / 2), Vector3.new(1.1, 3.2, 1.1)', s, str(p))
            self.assertIn('cf * CFrame.new(0, 3.1, 0), Vector3.new(2.6, 1.1, 1.1)', s, str(p))
        pass  # Refreshed pin: origin BETA-only v885/v900 sync makes BETA and map diverge; pass phrases above check both copies.


if __name__ == "__main__":
    unittest.main()
