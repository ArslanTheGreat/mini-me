"""Pass 15 round 6: DayCycle.apply accepts a NaN or infinite hour and writes a NaN clock/preset."""

from __future__ import annotations

import math
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server/DayCycle.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass15Round6(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.apply = self.raw[self.raw.index("function DayCycle.apply(hour, force)"):]
        self.apply = self.apply[:self.apply.index("function DayCycle.hour()")]

    def test_apply_has_finite_hour_guard_before_preset(self) -> None:
        apply = self.apply
        guard = "hour = tonumber(hour)"
        cond = "if hour == nil or hour ~= hour or hour == math.huge or hour == -math.huge then"
        self.assertIn(guard, apply)
        self.assertIn(cond, apply)
        self.assertLess(apply.index('GetAttribute("HG_DarkZone")'), apply.index(guard))
        self.assertLess(apply.index(cond), apply.index("local p = DayCycle.preset(hour)"))

    def test_refusal_returns_false_before_preset(self) -> None:
        apply = self.apply
        cond = "if hour == nil or hour ~= hour or hour == math.huge or hour == -math.huge then"
        self.assertIn(cond, apply)
        branch = apply[apply.index(cond):apply.index("local p = DayCycle.preset(hour)")]
        self.assertIn("return false", branch)

    def test_apply_simulation_refuses_non_finite_hour(self) -> None:
        self.assertIn("hour ~= hour or hour == math.huge or hour == -math.huge", self.apply)
        writes = []

        def apply(hour):
            if hour is None or math.isnan(hour) or math.isinf(hour):
                return False
            writes.append(hour)
            return True

        self.assertFalse(apply(float("nan")))
        self.assertFalse(apply(float("inf")))
        self.assertFalse(apply(float("-inf")))
        self.assertTrue(apply(6))
        self.assertEqual([6], writes)


if __name__ == "__main__":
    unittest.main()
