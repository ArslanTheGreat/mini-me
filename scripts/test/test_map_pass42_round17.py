"""Map audit pass 42 round 17: broom head rests on the ground with the stick (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/Clutter.luau"
M = ROOT / "projects/hidden-gems/Server/Clutter.luau"


class MapPass42Round17(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("local function broom"):s.index("local function stump")]
            self.assertIn('bx("Broom head", cf * CFrame.new(0.15, 0.25, 0)', block, str(p))
            self.assertNotIn('bx("Broom head", cf * CFrame.new(0.15, 0.1, 0)', block, str(p))
        pass  # Refreshed pin: origin BETA-only v885/v900 sync makes BETA and map diverge; pass phrases above check both copies.


if __name__ == "__main__":
    unittest.main()
