"""Pass 2 round 4: night, dawn and dusk stay readable but are still too clear.

Fresh fault (topic 6): night haze 3.4 at density 0.34, dawn 2.8/0.32, dusk 2.9/0.32 and the
evening 3.0/0.32 let the far sky and the cliff edges read sharp at night. Every key now holds a
hazier air while brightness, ambient and outdoor ambient keep the floor at readable levels.
"""
from __future__ import annotations

import unittest

from scripts.test import light2_helpers as h

DAY = h.BETA / "server" / "DayCycle.luau"
DAY_MAP = h.MAP / "Server" / "DayCycle.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class NightDawnHazeTest(unittest.TestCase):
    def setUp(self) -> None:
        self.src = h.text(DAY)
        self.rows = {row["h"]: row for row in h.day_keys(self.src)}

    def test_every_hour_holds_the_hazy_floor(self) -> None:
        self.assertGreaterEqual(len(self.rows), 10)
        for hour, row in self.rows.items():
            self.assertGreaterEqual(row["den"], 0.34, f"hour {hour}: density {row['den']} is too thin")
            self.assertGreaterEqual(row["haze"], 2.9, f"hour {hour}: haze {row['haze']} is too clear")

    def test_night_keys_are_thicker(self) -> None:
        for hour in (0.0, 21.5, 24.0):
            row = self.rows[hour]
            self.assertGreaterEqual(row["den"], 0.36, f"night hour {hour}: density {row['den']} is too thin")
            self.assertGreaterEqual(row["haze"], 3.8, f"night hour {hour}: haze {row['haze']} is too clear")
        row = self.rows[4.5]
        self.assertGreaterEqual(row["den"], 0.35, "pre-dawn density is too thin")
        self.assertGreaterEqual(row["haze"], 3.5, "pre-dawn haze is too clear")

    def test_night_stays_readable(self) -> None:
        for hour in (0.0, 21.5, 24.0):
            row = self.rows[hour]
            self.assertGreaterEqual(row["b"], 0.90, f"night hour {hour}: brightness below readable")
            self.assertGreaterEqual(min(row["out"]), 74, f"night hour {hour}: outdoor ambient too dark")
            self.assertGreaterEqual(min(row["amb"]), 48, f"night hour {hour}: ambient too dark")

    def test_dawn_and_dusk_are_hazy_and_warm(self) -> None:
        for hour in (6.0, 18.1):
            row = self.rows[hour]
            self.assertGreaterEqual(row["den"], 0.36, f"hour {hour}: density is too thin")
            self.assertGreaterEqual(row["haze"], 3.3, f"hour {hour}: haze is too clear")
            self.assertGreaterEqual(row["b"], 1.00, f"hour {hour}: brightness below the readable floor")
            self.assertGreaterEqual(max(row["out"]), 96, f"hour {hour}: outdoor ambient too dark")
            self.assertGreaterEqual(max(row["amb"]), 56, f"hour {hour}: ambient too dark")
            r, g, b = row["top"]
            self.assertGreaterEqual(r, g, f"hour {hour}: top shift lost its warm order")
            self.assertGreaterEqual(g, b, f"hour {hour}: top shift lost its warm order")
            self.assertGreaterEqual(r - b, 25, f"hour {hour}: top shift is not warm")
        evening = self.rows[20.0]
        self.assertGreaterEqual(evening["den"], 0.34, "evening density is too thin")
        self.assertGreaterEqual(evening["haze"], 3.4, "evening haze is too clear")
        self.assertGreaterEqual(evening["b"], 1.00, "evening is below the readable brightness floor")

    def test_both_copies_match(self) -> None:
        self.assertEqual(h.text(DAY_MAP), self.src, "DayCycle map copy must match BETA")


if __name__ == "__main__":
    unittest.main()
