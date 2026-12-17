"""Pass 11 round 19: CastRigs.start resets the made counter on every start."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "CastRigs.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass11Round19(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.start = self.raw[self.raw.index("function CastRigs.start()"):]

    def test_start_resets_the_part_counter_first(self) -> None:
        self.assertIn("made = 0", self.start)
        self.assertLess(self.start.index("made = 0"), self.start.index('FindFirstChild("HG_CastRigs")'))

    def test_counter_is_still_bumped_per_part(self) -> None:
        self.assertIn("made += 1", self.raw)
        self.assertIn("local made = 0", self.raw)

    def test_second_start_simulation_reports_the_same_total(self) -> None:
        made = 0
        for _ in range(2):
            made = 0
            made += 3
            made += 4
        self.assertEqual(made, 7)
        self.assertLess(self.start.index("made = 0"), self.start.index("local lines = {}"))


if __name__ == "__main__":
    unittest.main()
