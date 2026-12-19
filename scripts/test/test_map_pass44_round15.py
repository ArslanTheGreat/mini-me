"""Map audit pass 44 round 15: pulley rope spans wheel rim to basket rim (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/Clutter.luau"
M = ROOT / "projects/hidden-gems/Server/Clutter.luau"


class MapPass44Round15(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("local function pulleyBasket"):s.index("local function shrine")]
            self.assertNotIn('bx("Pulley rope", cf * CFrame.new(0.6, 1.9, 0), Vector3.new(0.05, 1.8, 0.05)', block, str(p))
            self.assertIn('bx("Pulley rope", cf * CFrame.new(0.6, 1.81, 0), Vector3.new(0.05, 1.22, 0.05), C.cloth, M.Fabric, false)', block, str(p))
        pass  # Refreshed pin: origin BETA-only v885/v900 sync makes BETA and map diverge; pass phrases above check both copies.


if __name__ == "__main__":
    unittest.main()
