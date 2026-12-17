"""Pass 2 round 1: the noon air is still thin and blue-lit; the day keys go dimmer and hazier.

Fresh fault (topic 1): the noon sky still read as blue daylight because the noon Atmosphere was
the thinnest row of the day (density 0.28, haze 2.1) and the sun tint stayed high (decay 106,94,88,
colour 146,136,124). The day keys 9.0 / 12.0 / 15.0 now hold a denser, hazier, warmer-dusk air.
"""
from __future__ import annotations

import unittest

from scripts.test import light2_helpers as h

DAY = h.BETA / "server" / "DayCycle.luau"
DAY_MAP = h.MAP / "Server" / "DayCycle.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class NoonAirTest(unittest.TestCase):
    def setUp(self) -> None:
        self.src = h.text(DAY)
        self.rows = {row["h"]: row for row in h.day_keys(self.src)}

    def test_day_keys_are_denser_and_hazier(self) -> None:
        for hour in (9.0, 12.0, 15.0):
            row = self.rows[hour]
            self.assertGreaterEqual(row["den"], 0.34, f"hour {hour}: density {row['den']} is still thin")
            self.assertGreaterEqual(row["haze"], 2.9, f"hour {hour}: haze {row['haze']} is still clear")
            self.assertLessEqual(max(row["decay"]), 88, f"hour {hour}: sky decay {row['decay']} is too blue-bright")
            self.assertLessEqual(max(row["atmo"]), 140, f"hour {hour}: air colour {row['atmo']} is near white")

    def test_noon_is_the_hazy_dusk_the_owner_asked_for(self) -> None:
        noon = self.rows[12.0]
        self.assertGreaterEqual(noon["den"], 0.35, "noon density is still the thinnest of the day")
        self.assertGreaterEqual(noon["haze"], 3.0, "noon haze is still under 3")
        self.assertLessEqual(max(noon["decay"]), 86, f"noon decay {noon['decay']} still reads blue daylight")
        self.assertLessEqual(max(noon["atmo"]), 134, f"noon air colour {noon['atmo']} still reads daylight")
        r, g, b = noon["top"]
        self.assertGreaterEqual(r, g, "noon top shift lost its warm order")
        self.assertGreaterEqual(g, b, "noon top shift lost its warm order")
        self.assertGreaterEqual(r - b, 25, "noon top shift is not warm")

    def test_noon_stays_readable(self) -> None:
        noon = self.rows[12.0]
        self.assertGreaterEqual(noon["b"], 0.85, "noon brightness fell below readable")
        self.assertLessEqual(noon["b"], 1.45, "noon brightness is a floodlight")
        self.assertGreaterEqual(noon["exp"], -0.05, "noon exposure too dark")
        self.assertLessEqual(noon["exp"], 0.05, "noon exposure washes the stone out")
        self.assertLessEqual(max(noon["out"]), 150, "outdoor ambient is white")
        self.assertLessEqual(max(noon["fog"]), 140, "fog is overexposed")

    def test_both_copies_hold_the_same_day_keys(self) -> None:
        self.assertEqual(h.text(DAY_MAP), self.src, "DayCycle map copy must match BETA")


if __name__ == "__main__":
    unittest.main()
