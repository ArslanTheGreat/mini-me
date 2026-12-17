"""Pass 15 round 8: GirlUltimate.watchWorld lets a NaN HG_Fled value poison seen so later valid rows never pay."""

from __future__ import annotations

import math
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server/GirlUltimate.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass15Round8(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.watch = self.raw[self.raw.index("local function watchWorld(thing: Instance)"):self.raw.index("workspace.DescendantAdded:Connect(watchWorld)")]

    def test_flight_initial_is_finite(self) -> None:
        section = self.watch
        self.assertIn('local initial = tonumber(thing:GetAttribute("HG_Fled"))', section)
        self.assertIn("if initial == nil or initial ~= initial or initial == math.huge or initial == -math.huge then", section)
        self.assertLess(section.index("local initial"), section.index("local seen = initial"))
        self.assertLess(section.index("local seen = initial"), section.index('watch(thing, "HG_Fled", "fight"'))

    def test_watcher_ignores_non_finite_value(self) -> None:
        section = self.watch
        self.assertIn("if now == nil or now ~= now or now == math.huge or now == -math.huge then", section)
        callback = section[section.index('watch(thing, "HG_Fled", "fight"'):]
        self.assertIn("return false", callback)
        self.assertLess(callback.index("return false"), callback.index("seen = now"))

    def test_fled_simulation_survives_nan(self) -> None:
        self.assertIn("now == nil or now ~= now or now == math.huge or now == -math.huge", self.watch)
        seen = [0]
        paid = []

        def watch(value):
            if value is None:
                return False
            try:
                now = float(value)
            except (TypeError, ValueError):
                return False
            if math.isnan(now) or math.isinf(now):
                return False
            rose = now > seen[0]
            seen[0] = now
            paid.append(rose)
            return rose

        for value in (float("nan"), 1, 1, float("inf"), 2):
            watch(value)
        self.assertEqual([True, False, True], paid)
        self.assertEqual(2.0, seen[0])


if __name__ == "__main__":
    unittest.main()
