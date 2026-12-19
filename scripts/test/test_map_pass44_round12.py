"""Map audit pass 44 round 12: board stack sits on the ground (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/Clutter.luau"
M = ROOT / "projects/hidden-gems/Server/Clutter.luau"


class MapPass44Round12(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("local function boards"):s.index("local function barrels")]
            self.assertNotIn("cf * CFrame.new(0, 0.2, 1.0)", block, str(p))
            self.assertIn('bx("Board stack", cf * CFrame.new(0, 0.15, 1.0)', block, str(p))
        pass  # Refreshed pin: origin BETA-only v885/v900 sync makes BETA and map diverge; pass phrases above check both copies.


if __name__ == "__main__":
    unittest.main()
