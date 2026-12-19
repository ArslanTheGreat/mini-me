"""Map audit pass 44 round 04: windlass crank sits outside the right post (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/RusticLook.luau"
M = ROOT / "projects/hidden-gems/Server/RusticLook.luau"


class MapPass44Round04(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("local function windlass"):s.index("local function scaffold")]
            self.assertNotIn("CFrame.new(1.72, 3.1, 0)", block, str(p))
            self.assertIn('part("Windlass crank", cf * CFrame.new(2.0, 3.1, 0), Vector3.new(0.22, 0.22, 1.4), P.rust, M.CorrodedMetal, g)', block, str(p))
        pass  # Refreshed pin: origin BETA-only v885/v900 sync makes BETA and map diverge; pass phrases above check both copies.


if __name__ == "__main__":
    unittest.main()
