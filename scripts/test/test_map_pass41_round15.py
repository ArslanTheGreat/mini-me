"""Map audit pass 41 round 15: Clutter barrel bands wrap around the barrel upright."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/Clutter.luau"
M = ROOT / "projects/hidden-gems/Server/Clutter.luau"


class MapPass41Round15(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn('cyl("Barrel band", cf * CFrame.new(i * 1.1 - 0.6, 0.9, (i % 2) * 0.5) * CFrame.Angles(0, 0, math.rad(90)), 0.58, 0.12', s, str(p))
            self.assertNotIn('cyl("Barrel band", cf * CFrame.new(i * 1.1 - 0.6, 0.9, (i % 2) * 0.5), 0.58', s, str(p))
        pass  # Refreshed pin: origin BETA-only v885/v900 sync makes BETA and map diverge; pass phrases above check both copies.


if __name__ == "__main__":
    unittest.main()
