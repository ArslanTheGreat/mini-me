"""Pass 14 round 9: DayCycle.start reads a NaN or infinite HG_HoldHour attribute into hourNow without a finite check."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server/DayCycle.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass14Round9(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.start = self.raw[self.raw.index("function DayCycle.start()"):self.raw.index("function DayCycle.stop()")]
    def test_start_hour_is_finite_checked(self) -> None:
        self.assertIn("if startHour ~= startHour or startHour == math.huge or startHour == -math.huge then", self.start)
        self.assertIn("startHour = 8.0", self.start)

    def test_start_hour_guard_before_modulo(self) -> None:
        self.assertLess(self.start.index("if startHour ~= startHour"), self.start.index("hourNow = startHour % 24"))

    def test_start_hour_simulation(self) -> None:
        self.assertIn("if startHour ~= startHour or startHour == math.huge or startHour == -math.huge then", self.start)
        def start_hour(raw):
            value = raw if raw is not None else 8.0
            if value != value or abs(value) == float("inf"):
                value = 8.0
            return value % 24
        self.assertEqual(8.0, start_hour(float("nan")))
        self.assertEqual(8.0, start_hour(float("inf")))
        self.assertEqual(19.0, start_hour(19.0))

if __name__ == "__main__":
    unittest.main()
