"""Map audit pass 42 round 15: look rope coil sits on the ground (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/RusticLook.luau"
M = ROOT / "projects/hidden-gems/Server/RusticLook.luau"


class MapPass42Round15(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("local function ropeCoil"):s.index("local function sackPile")]
            self.assertIn('part("Rope coil", cf * CFrame.new(0, 0.3, 0), Vector3.new(1.6, 0.6, 1.6)', block, str(p))
            self.assertNotIn('part("Rope coil", cf * CFrame.new(0, 0.35, 0)', block, str(p))
        pass  # Refreshed pin: origin BETA-only v885/v900 sync makes BETA and map diverge; pass phrases above check both copies.


if __name__ == "__main__":
    unittest.main()
