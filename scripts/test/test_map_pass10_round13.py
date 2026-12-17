"""Pass 10 round 13: DayCycle.setHour(hold=false) leaves the old HG_HoldHour attribute in place."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
DAY = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "DayCycle.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass10Round13(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = DAY.read_text(encoding="utf-8")
        self.set_hour = self.raw[self.raw.index("function DayCycle.setHour(hour, hold)"):self.raw.index("function DayCycle.start()")]

    def test_releasing_a_hold_clears_the_workspace_attribute(self) -> None:
        self.assertIn("if hold ~= false then", self.set_hour)
        self.assertIn("workspace:SetAttribute(DayCycle.HOLD_ATTRIBUTE, hourNow)", self.set_hour)
        self.assertIn("\telse\n\t\tworkspace:SetAttribute(DayCycle.HOLD_ATTRIBUTE, nil)\n\tend", self.set_hour)
        self.assertLess(
            self.set_hour.index("SetAttribute(DayCycle.HOLD_ATTRIBUTE, hourNow)"),
            self.set_hour.index("SetAttribute(DayCycle.HOLD_ATTRIBUTE, nil)"),
        )

    def test_hold_flag_simulation(self) -> None:
        attrs: dict[str, float] = {}

        def set_hour(hour: float, hold: bool | None = None) -> None:
            h = max(0.0, min(24.0, hour)) % 24
            if hold is not False:
                attrs["HG_HoldHour"] = h
            else:
                attrs.pop("HG_HoldHour", None)

        set_hour(9.0)
        self.assertEqual(9.0, attrs["HG_HoldHour"])
        set_hour(14.0, False)
        self.assertNotIn("HG_HoldHour", attrs)
        set_hour(8.0, True)
        self.assertEqual(8.0, attrs["HG_HoldHour"])


if __name__ == "__main__":
    unittest.main()
