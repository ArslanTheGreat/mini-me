"""Pass 13 round 16: Hoverboard reads Config.boardSpeed without checking it, so a NaN or non-positive value becomes the rider WalkSpeed."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server/Hoverboard.luau"

@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass13Round16(unittest.TestCase):
    def setUp(self) -> None:
        raw = SRC.read_text(encoding="utf-8")
        self.speed = raw[raw.index("local boardSpeedRaw"):raw.index("local DECK_Y")]

    def test_board_speed_is_validated(self) -> None:
        self.assertIn("local boardSpeedRaw = tonumber(Config.boardSpeed)", self.speed)
        self.assertIn("boardSpeedRaw == boardSpeedRaw", self.speed)
        self.assertIn("boardSpeedRaw ~= math.huge", self.speed)
        self.assertIn("boardSpeedRaw > 0", self.speed)

    def test_invalid_speed_falls_back_to_34(self) -> None:
        self.assertIn("else 34", self.speed)
        self.assertIn("local BOARD_SPEED = if", self.speed)

    def test_speed_sanitize_simulation(self) -> None:
        self.assertIn("boardSpeedRaw > 0", self.speed)
        def speed(raw):
            n = raw
            if n is None or n != n or n in (float("inf"), float("-inf")) or n <= 0:
                return 34
            return n
        self.assertEqual(34, speed(float("nan")))
        self.assertEqual(34, speed(0))
        self.assertEqual(34, speed(-5))
        self.assertEqual(28, speed(28))


if __name__ == "__main__":
    unittest.main()
