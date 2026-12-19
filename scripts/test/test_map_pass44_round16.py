"""Map audit pass 44 round 16: shrine candle stands upright on the base top (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/Clutter.luau"
M = ROOT / "projects/hidden-gems/Server/Clutter.luau"


class MapPass44Round16(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("local function shrine(cf, s)"):s.index("local function lookoutSeat")]
            self.assertNotIn("CFrame.new(0.4, 0.5, 0.1), 0.06, 0.25", block, str(p))
            self.assertIn("cyl(\"Shrine candle\", cf * CFrame.new(0.4, 0.525, 0.1) * CFrame.Angles(0, 0, math.rad(90)), 0.06, 0.25, Color3.fromRGB(226, 216, 196), M.SmoothPlastic, false)", block, str(p))
        pass  # Refreshed pin: origin BETA-only v885/v900 sync makes BETA and map diverge; pass phrases above check both copies.


if __name__ == "__main__":
    unittest.main()
