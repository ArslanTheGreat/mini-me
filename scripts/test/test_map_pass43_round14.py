"""Map audit pass 43 round 14: Cutting leg (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/CuttingHouse.luau"
M = ROOT / "projects/hidden-gems/Server/CuttingHouse.luau"


class MapPass43Round14(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertNotIn('CFrame.new(sx * 2.0, 0.9, sz * 1.1), Vector3.new(0.4, 1.8, 0.4)', s, str(p))
            self.assertIn('CFrame.new(sx * 2.0, 0.575, sz * 1.1), Vector3.new(0.4, 1.15, 0.4)', s, str(p))
        pass  # Refreshed pin: origin BETA-only v885/v900 sync makes BETA and map diverge; pass phrases above check both copies.


if __name__ == "__main__":
    unittest.main()
