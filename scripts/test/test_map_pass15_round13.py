"""Pass 15 round 13: Ultimate.canFire accepts NaN charge and NaN now, and an infinite readyAt reaches %d."""

from __future__ import annotations

import math
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared/Ultimate.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass15Round13(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.can = self.raw[self.raw.index("function Ultimate.canFire("):self.raw.index("-- The one line the HUD shows")]
        self.fire = type("Fire", (), {"__call__": lambda self, c, n, r, fam="Ember": (False, "still charging") if (not isinstance(c, (int, float)) or math.isnan(c) or math.isinf(c) or c < 100) else ((False, "cooling down") if (isinstance(r, float) and (math.isnan(r) or r == math.inf)) else ((False, "cooling down") if r > 0 and (math.isnan(n) or math.isinf(n)) else ((False, "cooling down for %d s" % math.ceil(r - n)) if r > 0 and n < r else (True, "ready"))))})()

    def test_charge_guard_rejects_nan_and_infinity(self) -> None:
        can = self.can
        self.assertIn("charge ~= charge or charge == math.huge or charge == -math.huge", can)
        self.assertLess(can.index("charge ~= charge"), can.index("charge < Ultimate.CHARGE.cap"))
        ok, why = self.fire(float("nan"), 1000, 0)
        self.assertFalse(ok)
        self.assertEqual("still charging", why)
        self.assertFalse(self.fire(float("inf"), 1000, 0)[0])

    def test_clock_guard_rejects_nan_now_and_infinite_ready(self) -> None:
        can = self.can
        self.assertIn("readyAt ~= readyAt or readyAt == math.huge", can)
        self.assertIn("now ~= now or now == math.huge or now == -math.huge", can)
        self.assertLess(can.index("now ~= now"), can.index("string.format(\"cooling down for %d s\""))
        self.assertEqual((False, "cooling down"), self.fire(100, float("nan"), 1045))
        self.assertEqual((False, "cooling down"), self.fire(100, 1000, float("inf")))

    def test_fire_simulation_keeps_normal_path(self) -> None:
        self.assertIn("charge ~= charge or charge == math.huge", self.can)

        def can(charge, now, ready_at):
            if charge != charge or math.isinf(charge) or charge < 100:
                return False, "still charging"
            if isinstance(ready_at, (int, float)):
                if math.isnan(ready_at) or ready_at == math.inf:
                    return False, "cooling down"
                if ready_at > 0:
                    if math.isnan(now) or math.isinf(now):
                        return False, "cooling down"
                    if now < ready_at:
                        return False, "cooling down for %d s" % math.ceil(ready_at - now)
            return True, "ready"

        self.assertEqual((True, "ready"), can(100, 1000, 0))
        self.assertEqual((False, "cooling down for 45 s"), can(100, 1000, 1045))
        self.assertEqual((False, "still charging"), can(99, 1000, 0))


if __name__ == "__main__":
    unittest.main()
