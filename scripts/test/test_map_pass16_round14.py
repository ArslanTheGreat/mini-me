"""Pass 16 round 14: Guidance.restore accepts NaN/infinite step, counters and lastDust from a save."""

from __future__ import annotations

import math
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
FILES = [
    ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "Guidance.luau",
    ROOT / "projects" / "hidden-gems" / "Server" / "Guidance.luau",
]


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass16Round14(unittest.TestCase):
    def setUp(self) -> None:
        self.restores = []
        for path in FILES:
            raw = path.read_text(encoding="utf-8")
            start = raw.index("local function restore(")
            helper = raw.find("local function finiteNumber", 0, start)
            self.restores.append(raw[helper if helper >= 0 else start:raw.index("-- ---------------------------------------------------------------- targets")])

    def test_finite_number_helper_exists(self) -> None:
        for restore in self.restores:
            self.assertIn("local function finiteNumber(value, fallback)", restore)
            guard = "if n == nil or n ~= n or n == math.huge or n == -math.huge then"
            self.assertIn(guard, restore)
            self.assertIn("return fallback", restore[restore.index(guard):restore.index(guard) + 120])

    def test_step_counters_and_last_dust_use_helper(self) -> None:
        for restore in self.restores:
            self.assertIn("s.step = math.clamp(math.floor(finiteNumber(saved.step, 1)), 1, #STEPS + 1)", restore)
            for name in ("breaks", "stepBreaks", "taken", "cut", "dark", "earned", "pulls", "kills"):
                self.assertIn(f"s.{name} = math.max(0, math.floor(finiteNumber(saved.{name}, 0)))", restore)
            self.assertIn("s.lastDust = finiteNumber(saved.lastDust, s.lastDust)", restore)
            self.assertIn("s.daily[index].win = finiteNumber(slot.win, s.daily[index].win)", restore)
            self.assertIn("s.daily[index].have = math.max(0, math.floor(finiteNumber(slot.have, 0)))", restore)

    def test_bad_saved_numbers_fall_back_simulation(self) -> None:
        for restore in self.restores:
            self.assertIn("local function finiteNumber(value, fallback)", restore)

        def finite(value, fallback):
            if value is None or (isinstance(value, float) and (math.isnan(value) or math.isinf(value))):
                return fallback
            return value
        self.assertEqual(1, finite(float("nan"), 1))
        self.assertEqual(0, finite(float("inf"), 0))
        self.assertEqual(-1, finite(float("-inf"), -1))
        self.assertEqual(3, finite(3, 1))


if __name__ == "__main__":
    unittest.main()
