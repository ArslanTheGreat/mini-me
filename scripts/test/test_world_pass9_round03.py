"""World pass 9 round 3: Ultimate.canFire must reject non-finite charge and clock values."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "Ultimate.luau"
M = ROOT / "projects" / "hidden-gems" / "Shared" / "Ultimate.luau"


class T(unittest.TestCase):
    def test_fire_checks_charge_now_and_ready_at(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            fn = s[s.index("function Ultimate.canFire("):s.index("-- The one line the HUD shows")]
            self.assertIn('if type(charge) ~= "number" or charge ~= charge or charge == math.huge or charge == -math.huge or charge < Ultimate.CHARGE.cap then', fn, str(p))
            self.assertIn('if type(readyAt) == "number" and (readyAt ~= readyAt or readyAt == math.huge or readyAt == -math.huge) then', fn, str(p))
            self.assertIn('if type(now) ~= "number" or now ~= now or now == math.huge or now == -math.huge then', fn, str(p))
            self.assertIn('return false, "cooling down"', fn, str(p))
            self.assertLess(fn.index("charge ~= charge"), fn.index("charge < Ultimate.CHARGE.cap"), str(p))
            self.assertLess(fn.index("now ~= now"), fn.index('string.format("cooling down for %d s"'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
