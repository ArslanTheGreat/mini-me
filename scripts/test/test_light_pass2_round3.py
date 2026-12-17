"""Pass 2 round 3: the noon sun still climbs too high and the sky reads as blue midday.

Fresh fault (topic 1): GeographicLatitude was 24, which puts the noon sun almost overhead and
turns the Atmosphere into a bright blue midday wash. Latitude 52 lowers the whole sun arc so noon
keeps warm, long, dusk-like light. The drift check moves with the value.
"""
from __future__ import annotations

import re
import unittest

from scripts.test import light2_helpers as h

DAY = h.BETA / "server" / "DayCycle.luau"
DAY_MAP = h.MAP / "Server" / "DayCycle.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class LowSunTest(unittest.TestCase):
    def setUp(self) -> None:
        self.src = h.text(DAY)
        self.apply = self.src[self.src.index("function DayCycle.apply(hour, force)"):]
        self.apply = self.apply[:self.apply.index("function DayCycle.hour()")]

    def test_latitude_lowers_the_sun_arc(self) -> None:
        m = re.search(r"Lighting\.GeographicLatitude = ([0-9.]+)", self.apply)
        self.assertIsNotNone(m, "GeographicLatitude write is missing")
        assert m is not None
        latitude = float(m.group(1))
        self.assertGreaterEqual(latitude, 45, f"latitude {latitude} still puts the noon sun overhead")
        self.assertLessEqual(latitude, 60, f"latitude {latitude} would be a polar night")

    def test_drift_check_follows_the_latitude(self) -> None:
        latitude = re.search(r"Lighting\.GeographicLatitude = ([0-9.]+)", self.apply).group(1)
        self.assertIn("math.abs(Lighting.GeographicLatitude - %s) > 0.1" % latitude, self.apply)
        self.assertNotIn("Lighting.GeographicLatitude = 24", self.apply, "the old high-sun latitude is still written")

    def test_the_reason_stays_written(self) -> None:
        self.assertIn("low arc keeps the sun warm", self.src, "the comment that explains the low sun is gone")

    def test_both_copies_match(self) -> None:
        self.assertEqual(h.text(DAY_MAP), self.src, "DayCycle map copy must match BETA")


if __name__ == "__main__":
    unittest.main()
