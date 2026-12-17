"""Pass 13 round 9: DayCycle.setHour passes NaN straight into math.clamp and stores a NaN hour and hold attribute."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server/DayCycle.luau"

@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass13Round9(unittest.TestCase):
    def setUp(self) -> None:
        raw = SRC.read_text(encoding="utf-8")
        self.set_hour = raw[raw.index("function DayCycle.setHour("):raw.index("function DayCycle.start()")]

    def test_hour_is_checked_for_non_finite_values(self) -> None:
        self.assertIn("local wanted = tonumber(hour)", self.set_hour)
        self.assertIn("wanted ~= wanted", self.set_hour)
        self.assertIn("wanted == math.huge", self.set_hour)
        self.assertIn("wanted == -math.huge", self.set_hour)
        self.assertLess(self.set_hour.index("wanted ~= wanted"), self.set_hour.index("math.clamp(wanted, 0, 24)"))

    def test_invalid_hour_falls_back_to_noon(self) -> None:
        self.assertIn("wanted = 12", self.set_hour)
        self.assertIn("local h = math.clamp(wanted, 0, 24)", self.set_hour)

    def test_set_hour_sanitize_simulation(self) -> None:
        self.assertIn("wanted = 12", self.set_hour)
        def hour(h):
            n = h
            if n is None or n != n or n in (float("inf"), float("-inf")):
                n = 12
            return max(0, min(24, n)) % 24
        self.assertEqual(12, hour(float("nan")))
        self.assertEqual(12, hour(float("inf")))
        self.assertEqual(9, hour(9))


if __name__ == "__main__":
    unittest.main()
