"""Pass 15 round 16: TravelDoors.joinSource keeps NaN from tele.from or SourcePlaceId as the arrival source."""

from __future__ import annotations

import math
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server/TravelDoors.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass15Round16(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.join = self.raw[self.raw.index("local function joinSource(player: Player)"):self.raw.index("local function placeOnArrival(")]

    def test_tele_from_is_finite_sanitised(self) -> None:
        src = self.join
        self.assertIn("from = tonumber(tele.from) or 0", src)
        guard = "if from ~= from or from == math.huge or from == -math.huge then"
        self.assertIn(guard, src)
        self.assertLess(src.index("from = tonumber(tele.from) or 0"), src.index(guard))
        self.assertLess(src.index(guard), src.index("from = 0", src.index(guard)))

    def test_source_place_id_is_finite_sanitised(self) -> None:
        src = self.join
        guard = "if from ~= from or from == math.huge or from == -math.huge then"
        self.assertIn("from = tonumber(data.SourcePlaceId) or 0", src)
        self.assertIn(guard, src)
        self.assertGreaterEqual(src.count(guard), 2)
        self.assertLess(src.index("from = tonumber(data.SourcePlaceId) or 0"), src.rindex(guard))

    def test_join_source_simulation_rejects_nan(self) -> None:
        self.assertIn("from ~= from or from == math.huge or from == -math.huge", self.join)

        def join_source(tele_from, source_place):
            def finite(value):
                try:
                    number = float(value)
                except (TypeError, ValueError):
                    return 0
                if math.isnan(number) or math.isinf(number):
                    return 0
                return number
            found = finite(tele_from) if tele_from is not None else 0
            if found == 0:
                found = finite(source_place)
            return found

        self.assertEqual(123, join_source(float("nan"), 123))
        self.assertEqual(0, join_source(float("nan"), float("nan")))
        self.assertEqual(0, join_source(float("inf"), float("inf")))
        self.assertEqual(99, join_source(99, 123))


if __name__ == "__main__":
    unittest.main()
