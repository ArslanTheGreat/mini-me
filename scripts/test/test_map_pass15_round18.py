"""Pass 15 round 18: UndergroundLight.leave copies a NaN or infinite HG_Hour into Lighting.ClockTime."""

from __future__ import annotations

import math
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "client/UndergroundLight.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass15Round18(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.leave = self.raw[self.raw.index("local function leave(name)"):self.raw.index("local accrued = 0")]

    def test_leave_checks_hour_finite(self) -> None:
        leave = self.leave
        cond = "if type(hour) == \"number\" and hour == hour and hour ~= math.huge and hour ~= -math.huge then"
        self.assertIn(cond, leave)
        self.assertIn("Lighting.ClockTime = hour", leave)
        self.assertLess(leave.index("local hour = workspace:GetAttribute(\"HG_Hour\")"), leave.index(cond))
        self.assertLess(leave.index(cond), leave.index("Lighting.ClockTime = hour"))

    def test_leave_simulation_ignores_non_finite_hour(self) -> None:
        self.assertIn("hour == hour and hour ~= math.huge and hour ~= -math.huge", self.leave)
        clock = [8.0]

        def clock_time(hour):
            if isinstance(hour, (int, float)) and hour == hour and not math.isinf(hour):
                clock[0] = hour
            return clock[0]

        self.assertEqual(8.0, clock_time(float("nan")))
        self.assertEqual(8.0, clock_time(float("inf")))
        self.assertEqual(14.0, clock_time(14))

    def test_leave_still_clears_cave_area(self) -> None:
        leave = self.leave
        self.assertIn('workspace:SetAttribute("HG_CaveArea", nil)', leave)
        self.assertIn("hour == hour", leave)
        self.assertLess(leave.index("workspace:GetAttribute(\"HG_Hour\")"), leave.index("workspace:SetAttribute(\"HG_CaveArea\", nil)"))


if __name__ == "__main__":
    unittest.main()
