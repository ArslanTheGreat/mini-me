"""Map audit pass 41 round 20: Clutter pulley basket arm has a post that carries it."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/Clutter.luau"
M = ROOT / "projects/hidden-gems/Server/Clutter.luau"


class MapPass41Round20(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("local function pulleyBasket(cf, s)"):s.index("local function shrine(cf, s)")]
            self.assertIn('bx("Pulley post", cf * CFrame.new(-0.6, 1.5, 0), Vector3.new(0.2, 3.0, 0.2), C.beam, M.Wood, false)', block, str(p))
            self.assertLess(block.index('bx("Pulley post"'), block.index('bx("Pulley arm"'), str(p))
        pass  # Refreshed pin: origin BETA-only v885/v900 sync makes BETA and map diverge; pass phrases above check both copies.


if __name__ == "__main__":
    unittest.main()
