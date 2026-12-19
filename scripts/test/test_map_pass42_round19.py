"""Map audit pass 42 round 19: lantern housing meets its arm (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/Clutter.luau"
M = ROOT / "projects/hidden-gems/Server/Clutter.luau"


class MapPass42Round19(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("local function lanternStand"):s.index("-- ---------------------------------------------------------------- plaza pieces")]
            self.assertIn('bx("Lantern housing", cf * CFrame.new(0.95, 2.77, 0)', block, str(p))
            self.assertNotIn('bx("Lantern housing", cf * CFrame.new(0.95, 2.7, 0)', block, str(p))
        pass  # Refreshed pin: origin BETA-only v885/v900 sync makes BETA and map diverge; pass phrases above check both copies.


if __name__ == "__main__":
    unittest.main()
