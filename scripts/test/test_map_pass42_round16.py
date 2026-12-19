"""Map audit pass 42 round 16: scaffold ladder reaches the top plank (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/RusticLook.luau"
M = ROOT / "projects/hidden-gems/Server/RusticLook.luau"


class MapPass42Round16(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("local function scaffold"):s.index("local function bellPost")]
            self.assertIn('CFrame.new(-2.9, 3.6, 0), Vector3.new(0.22, 7.2, 0.22)', block, str(p))
            self.assertIn('CFrame.new(-2.9, 3.6, 1.0), Vector3.new(0.22, 7.2, 0.22)', block, str(p))
            self.assertIn("for i = 1, 7 do", block, str(p))
        pass  # Refreshed pin: origin BETA-only v885/v900 sync makes BETA and map diverge; pass phrases above check both copies.


if __name__ == "__main__":
    unittest.main()
