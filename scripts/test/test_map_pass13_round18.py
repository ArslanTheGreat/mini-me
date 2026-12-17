"""Pass 13 round 18: Cinema.play accepts a NaN, infinite, zero or negative seconds value, so the cinematic span divides by a bad number and the watchdog delay is invalid."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "client/UltimateCinema.luau"

@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass13Round18(unittest.TestCase):
    def setUp(self) -> None:
        raw = SRC.read_text(encoding="utf-8")
        self.play = raw[raw.index("function Cinema.play("):raw.index("local function bindLiveCamera")]

    def test_seconds_is_validated_before_playing(self) -> None:
        self.assertIn("if seconds ~= seconds or seconds == math.huge or seconds == -math.huge or seconds <= 0 then", self.play)
        self.assertLess(self.play.index("if seconds ~= seconds"), self.play.index("if playing then"))

    def test_invalid_seconds_falls_back_to_default(self) -> None:
        branch = self.play[self.play.index("if seconds ~= seconds"):self.play.index("if playing then")]
        self.assertIn("seconds = Cinema.SECONDS", branch)

    def test_seconds_sanitize_simulation(self) -> None:
        self.assertIn("seconds = Cinema.SECONDS", self.play)
        def seconds(raw, default=4.2):
            n = default if raw is None else raw
            if n != n or n in (float("inf"), float("-inf")) or n <= 0:
                n = default
            return n
        self.assertEqual(4.2, seconds(float("nan")))
        self.assertEqual(4.2, seconds(0))
        self.assertEqual(4.2, seconds(-1))
        self.assertEqual(2.0, seconds(2.0))


if __name__ == "__main__":
    unittest.main()
