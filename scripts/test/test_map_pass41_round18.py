"""Map audit pass 41 round 18: Clutter climb rope coils lie flat and stack without gaps."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/Clutter.luau"
M = ROOT / "projects/hidden-gems/Server/Clutter.luau"


class MapPass41Round18(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("local function ropeCoil(cf, s)"):s.index("local function pulleyBasket(cf, s)")]
            self.assertIn("CFrame.new(0, 0.07 + (i - 1) * 0.14, 0) * CFrame.Angles(0, 0, math.rad(90))", block, str(p))
            self.assertNotIn("CFrame.new(0, 0.15 + i * 0.16, 0)", block, str(p))
        pass  # Refreshed pin: origin BETA-only v885/v900 sync makes BETA and map diverge; pass phrases above check both copies.


if __name__ == "__main__":
    unittest.main()
