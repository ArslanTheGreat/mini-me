"""Map audit pass 44 round 03: windlass rope spans bucket top to drum underside (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/RusticLook.luau"
M = ROOT / "projects/hidden-gems/Server/RusticLook.luau"


class MapPass44Round03(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("local function windlass"):s.index("local function scaffold")]
            self.assertNotIn("CFrame.new(0, 2.2, 0), Vector3.new(0.2, 2.2, 0.2)", block, str(p))
            self.assertIn('part("Windlass rope", cf * CFrame.new(0, 1.875, 0), Vector3.new(0.2, 1.35, 0.2), P.stoneWarm, M.Fabric, g)', block, str(p))
        pass  # Refreshed pin: origin BETA-only v885/v900 sync makes BETA and map diverge; pass phrases above check both copies.


if __name__ == "__main__":
    unittest.main()
